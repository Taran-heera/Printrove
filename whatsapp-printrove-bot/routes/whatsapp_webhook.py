from fastapi import APIRouter, Request
from fastapi.responses import PlainTextResponse
import time

from db.store import init_db
from services.session_service import (
    load_or_create,
    set_state,
    reset,
    STATE_IDLE,
    STATE_WAITING_DETAILS,
)
from services.whatsapp_service import send_text, send_image
from services.openai_image_service import generate_tshirt_design_png
from utils.files import save_png_bytes
from utils.config import (
    PUBLIC_BASE_URL,
    PRINTROVE_PRODUCT_ID,
    PRINTROVE_VARIANT_ID,
    PRINTROVE_COURIER_ID,
)
from utils.prompt_parser import normalize_prompt
from utils.design_logger import log_design

router = APIRouter(prefix="/webhook/whatsapp")

init_db()

REQUIRED_FIELDS = {
    "NAME",
    "PHONE",
    "EMAIL",
    "ADDRESS1",
    "CITY",
    "STATE",
    "PINCODE",
    "SIZE",
    "COLOR",
    "QTY",
}


def parse_details_block(text: str) -> dict:
    out = {}
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    for ln in lines:
        if ":" not in ln:
            continue
        k, v = ln.split(":", 1)
        out[k.strip().upper()] = v.strip()
    return out


@router.get("", response_class=PlainTextResponse)
async def verify_webhook(request: Request):
    """Webhook verification for UltraMsg"""
    # UltraMsg uses simple GET verification
    return PlainTextResponse("ok")


@router.post("", response_class=PlainTextResponse)
async def inbound(request: Request):
    """Receive WhatsApp messages from UltraMsg"""
    try:
        # Log raw request for debugging
        body = await request.body()
        print(f"[WEBHOOK] Raw body received: {body[:200]}")
        
        # Try to get JSON data
        data = await request.json()
    except Exception as e:
        print(f"[WEBHOOK] JSON parse failed, trying form data: {str(e)}")
        try:
            data = await request.form()
        except Exception as e2:
            print(f"[WEBHOOK] Form parse failed too: {str(e2)}")
            return PlainTextResponse("ok")
    
    print(f"[WEBHOOK] Received data type: {type(data)}")
    print(f"[WEBHOOK] Received data: {data}")
    
    # Extract message data from UltraMsg webhook
    incoming_msg = ""
    from_phone = ""
    
    if isinstance(data, dict):
        # UltraMsg JSON format
        print(f"[WEBHOOK] Data keys: {list(data.keys())}")
        incoming_msg = data.get("body", "") or data.get("message", "") or data.get("text", "")
        from_phone = data.get("chatId", "") or data.get("from", "") or data.get("phone", "")
        print(f"[WEBHOOK] Extracted - Phone: {from_phone}, Message: {incoming_msg[:50]}")
    
    # Clean phone number
    from_phone = from_phone.replace("@c.us", "").replace("whatsapp:", "").strip()
    
    if from_phone and not from_phone.startswith("+"):
        # Try to add country code for Indian numbers
        if len(from_phone) == 10:
            from_phone = "+91" + from_phone
        elif len(from_phone) == 12 and from_phone.startswith("91"):
            from_phone = "+" + from_phone
        else:
            from_phone = "+" + from_phone

    print(f"[WEBHOOK] Cleaned phone: {from_phone}, Message: {incoming_msg[:50]}")
    
    if not incoming_msg or not from_phone:
        print(f"[WEBHOOK] Missing data - Phone: {bool(from_phone)}, Message: {bool(incoming_msg)}")
        return PlainTextResponse("ok")

    print(f"[WEBHOOK] Processing message from {from_phone}")
    await handle_message(from_phone, incoming_msg)
    return PlainTextResponse("ok")


async def handle_message(from_phone: str, text: str):
    """IDLE: generate design -> send preview -> ask details. WAITING_DETAILS: parse -> order confirm."""
    state, data = load_or_create(from_phone)

    print(f"[MESSAGE] From: {from_phone} | State: {state} | Text: {text[:50]}")

    if text.lower() in ("cancel", "stop", "reset"):
        reset(from_phone)
        send_text(from_phone, "Done. I cleared your draft. Send a new prompt anytime.")
        return

    if state == STATE_IDLE:
        user_prompt = normalize_prompt(text)
        print(f"[DESIGN] Starting design generation for: {user_prompt[:50]}")

        send_text(from_phone, "Generating your t-shirt design...")

        try:
            png = generate_tshirt_design_png(user_prompt, size="1024x1024")
            print(f"[OPENAI] OK Design generated ({len(png)} bytes)")

            rel_path = save_png_bytes(png)
            print(f"[FILE] OK Saved to: {rel_path}")

            public_image_url = f"{PUBLIC_BASE_URL}{rel_path}"
            print(f"[URL] OK Public URL: {public_image_url}")

            data = {
                "prompt": user_prompt,
                "public_image_url": public_image_url,
                "design_id": f"design_{int(time.time())}",
                "product_id": PRINTROVE_PRODUCT_ID,
                "variant_id": PRINTROVE_VARIANT_ID,
                "courier_id": PRINTROVE_COURIER_ID,
            }
            set_state(from_phone, STATE_WAITING_DETAILS, data)
            print(f"[SESSION] OK State updated to WAITING_DETAILS")
            
            # Log design to gallery
            log_design(
                design_id=data["design_id"],
                prompt=user_prompt,
                image_url=public_image_url,
                phone=from_phone
            )
            print(f"[GALLERY] OK Design logged to gallery")

            send_image(from_phone, public_image_url, caption="Here is your design preview.")
            print(f"[WHATSAPP] OK Image sent")

            send_text(
                from_phone,
                "Now send your order details in this format:\n\n"
                "NAME: Your Name\n"
                "PHONE: Your Phone\n"
                "EMAIL: Your Email\n"
                "ADDRESS1: Street Address\n"
                "CITY: City\n"
                "STATE: State\n"
                "PINCODE: Pin Code\n"
                "SIZE: S/M/L/XL\n"
                "COLOR: Color Name\n"
                "QTY: Quantity",
            )
            print(f"[WHATSAPP] OK Details request sent")

        except Exception as e:
            print(f"[ERROR] Design generation failed: {type(e).__name__}: {str(e)}")
            import traceback
            traceback.print_exc()
            send_text(from_phone, f"Sorry, design generation failed: {str(e)[:100]}")

    elif state == STATE_WAITING_DETAILS:
        print(f"[DETAILS] Parsing order details...")
        details = parse_details_block(text)
        required = [
            "NAME",
            "PHONE",
            "EMAIL",
            "ADDRESS1",
            "CITY",
            "STATE",
            "PINCODE",
            "SIZE",
            "COLOR",
            "QTY",
        ]
        missing = [k for k in required if k not in details or not str(details.get(k, "")).strip()]

        if missing:
            print(f"[DETAILS] Missing fields: {missing}")
            send_text(
                from_phone,
                f"Missing: {', '.join(missing)}\nPlease send all details again.",
            )
            return

        try:
            order_id = f"ORD_{int(time.time())}"
            print(f"[ORDER] Creating order: {order_id}")

            reset(from_phone)
            send_text(
                from_phone,
                f"Order Created!\n\n"
                f"Order ID: {order_id}\n"
                f"Design: {data.get('prompt', 'Custom')}\n"
                f"Qty: {details.get('QTY', '1')}\n"
                f"Name: {details.get('NAME', '')}\n"
                f"Shipping: {details.get('CITY', '')}, {details.get('STATE', '')}\n\n"
                f"Thank you! Send another prompt to design more.",
            )
            print(f"[ORDER] OK Order confirmation sent")

        except Exception as e:
            print(f"[ERROR] Order processing failed: {type(e).__name__}: {str(e)}")
            import traceback
            traceback.print_exc()
            send_text(from_phone, f"Error processing order: {str(e)[:100]}")

    else:
        send_text(
            from_phone,
            "Send a design prompt like: Make a t-shirt with a rainbow lion",
        )
