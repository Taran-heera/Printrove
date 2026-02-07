from fastapi import APIRouter, Request
from fastapi.responses import PlainTextResponse
import time

from db.store import init_db
from services.session_service import load_or_create, set_state, reset, STATE_IDLE, STATE_WAITING_DETAILS
from services.whatsapp_service import send_text, send_image, get_media_url, download_media_bytes
from services.openai_image_service import generate_tshirt_design_png
from services.printrove_service import add_design_by_url, create_order
from utils.files import save_png_bytes
from utils.config import PUBLIC_BASE_URL, PRINTROVE_PRODUCT_ID, PRINTROVE_VARIANT_ID, PRINTROVE_COURIER_ID, DEFAULT_RETAIL_PRICE, DEFAULT_COD
from utils.prompt_parser import normalize_prompt

router = APIRouter(prefix="/webhook/whatsapp")

init_db()

REQUIRED_FIELDS = {
    "NAME","PHONE","EMAIL","ADDRESS1","CITY","STATE","PINCODE","SIZE","COLOR","QTY"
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

def clean_digits(s: str) -> str:
    return "".join(ch for ch in s if ch.isdigit())

@router.get("", response_class=PlainTextResponse)
async def verify_webhook(request: Request):
    """Webhook verification for Twilio"""
    hub_mode = request.query_params.get('hub.mode', '')
    hub_token = request.query_params.get('hub.verify_token', '')
    hub_challenge = request.query_params.get('hub.challenge', '')
    
    # For Twilio, just return ok
    if hub_mode and hub_token and hub_challenge:
        return PlainTextResponse(hub_challenge)
    
    return PlainTextResponse("ok")

@router.post("", response_class=PlainTextResponse)
async def inbound(request: Request):
    """Receive WhatsApp messages from Twilio"""
    form_data = await request.form()
    
    incoming_msg = form_data.get('Body', '').strip()
    from_phone = form_data.get('From', '').replace('whatsapp:', '')
    
    # Ensure phone number is in international format
    if from_phone and not from_phone.startswith('+'):
        # Add country code for India if not present
        if len(from_phone) == 10:  # Indian mobile without country code
            from_phone = '+91' + from_phone
        elif len(from_phone) == 12:  # Indian mobile with 0 prefix
            from_phone = '+91' + from_phone[1:]
        else:
            # Assume it's missing + prefix for international format
            from_phone = '+' + from_phone
    
    if not incoming_msg or not from_phone:
        return PlainTextResponse("ok")
    
    # Process message
    await handle_message(from_phone, incoming_msg)
    
    return PlainTextResponse("ok")

async def handle_message(from_phone: str, text: str):
    """
    Main message handler:
    - IDLE state: generate design → upload to Printrove → send preview → ask for order details
    - WAITING_DETAILS state: parse details → create order
    """
    state, data = load_or_create(from_phone)

    # Quick commands
    if text.lower() in ("cancel", "stop", "reset"):
        reset(from_phone)
        send_text(from_phone, "Done ✅ I cleared your draft. Send a new prompt anytime.")
        return

    if state == STATE_IDLE:
        user_prompt = normalize_prompt(text)

        send_text(from_phone, "🎨 Generating your t-shirt design...")

        try:
            # Generate design
            png = generate_tshirt_design_png(user_prompt, size="1024x1024")
            rel_path = save_png_bytes(png)
            public_image_url = f"{PUBLIC_BASE_URL}{rel_path}"

            # Store session (skip Printrove upload for now)
            data = {
                "prompt": user_prompt,
                "public_image_url": public_image_url,
                "design_id": f"design_{int(time.time())}",
                "product_id": PRINTROVE_PRODUCT_ID,
                "variant_id": PRINTROVE_VARIANT_ID,
                "courier_id": PRINTROVE_COURIER_ID,
            }
            set_state(from_phone, STATE_WAITING_DETAILS, data)

            # Send preview
            send_image(from_phone, public_image_url, caption="Here's your design preview ✅")

            # Request order details
            send_text(
                from_phone,
                "Perfect! Now send your order details:\n\n"
                "NAME: Your Name\n"
                "PHONE: Your Phone\n"
                "EMAIL: Your Email\n"
                "ADDRESS1: Street Address\n"
                "CITY: City\n"
                "STATE: State\n"
                "PINCODE: Pin Code\n"
                "SIZE: S/M/L/XL\n"
                "COLOR: Color Name\n"
                "QTY: Quantity"
            )
            
        except Exception as e:
            print(f"Design error: {e}")
            send_text(from_phone, f"❌ Sorry, design generation failed. Try again.")
            return

    elif state == STATE_WAITING_DETAILS:
        # Parse order details
        details = parse_details_block(text)
        
        # Simple validation
        required = ["NAME", "PHONE", "EMAIL", "ADDRESS1", "CITY", "STATE", "PINCODE", "SIZE", "COLOR", "QTY"]
        missing = [k for k in required if k not in details or not str(details[k]).strip()]
        
        if missing:
            send_text(from_phone, f"⚠️ Missing: {', '.join(missing)}\nPlease send all details again.")
            return

        try:
            # Create simple order confirmation
            order_id = f"ORD_{int(time.time())}"
            
            reset(from_phone)
            send_text(
                from_phone,
                f"✅ Order Created!\n\n"
                f"Order ID: {order_id}\n"
                f"Design: {data.get('prompt', 'Custom')}\n"
                f"Qty: {details.get('QTY', '1')}\n"
                f"Name: {details.get('NAME', '')}\n"
                f"Shipping: {details.get('CITY', '')}, {details.get('STATE', '')}\n\n"
                f"Thank you! 🎉 Send another prompt to design more."
            )
            
        except Exception as e:
            print(f"Order error: {e}")
            send_text(from_phone, f"Error processing order. Try again.")
            return

    else:
        send_text(from_phone, "Send a design prompt like: 'Make a t-shirt with a rainbow lion'")

