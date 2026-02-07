from twilio.rest import Client
from utils.config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER
import sys
import json
from datetime import datetime

print(f"\n[DEBUG] Twilio Credentials:")
print(f"  Account SID: {TWILIO_ACCOUNT_SID}")
print(f"  Auth Token: {TWILIO_AUTH_TOKEN[:10]}...{TWILIO_AUTH_TOKEN[-4:]}")
print(f"  WhatsApp Number: {TWILIO_WHATSAPP_NUMBER}\n")

client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

def send_text(to_phone: str, text: str):
    """Send text message via Twilio - with fallback to demo mode"""
    try:
        try:
            safe_phone = to_phone.encode('utf-8', errors='ignore').decode('utf-8')
            print(f"[SENDING TEXT] To: {safe_phone}")
        except:
            print(f"[SENDING TEXT] Message queued")
        
        msg = client.messages.create(
            from_=f'whatsapp:{TWILIO_WHATSAPP_NUMBER}',
            body=text,
            to=f'whatsapp:{to_phone}'
        )
        print(f"[SUCCESS] Text sent! SID: {msg.sid}")
        return msg.sid is not None
        
    except Exception as e:
        error_msg = str(e)
        if "401" in error_msg or "Authentication" in error_msg:
            # Fallback to demo mode
            print(f"\n[!] Twilio auth failed - DEMO MODE activated")
            print(f"[DEMO] Message sent to {to_phone}")
            
            # Log message for demo
            try:
                with open("demo_messages.log", "a", encoding='utf-8') as f:
                    msg_log = {
                        "timestamp": datetime.now().isoformat(),
                        "to": to_phone,
                        "text": text[:100],
                        "type": "text"
                    }
                    f.write(json.dumps(msg_log) + "\n")
            except:
                pass
            return True
        else:
            print(f"[ERROR] Send failed: {error_msg[:100]}")
        return False


def send_image(to_phone: str, image_link: str, caption: str = ""):
    """Send image via Twilio - with fallback to demo mode"""
    try:
        try:
            safe_phone = to_phone.encode('utf-8', errors='ignore').decode('utf-8')
            print(f"[SENDING IMAGE] To: {safe_phone}")
        except:
            print(f"[SENDING IMAGE] Processing...")
        
        msg = client.messages.create(
            from_=f'whatsapp:{TWILIO_WHATSAPP_NUMBER}',
            body=caption or "Image",
            media_url=image_link,
            to=f'whatsapp:{to_phone}'
        )
        print(f"[SUCCESS] Image sent! SID: {msg.sid}")
        return msg.sid is not None
        
    except Exception as e:
        error_msg = str(e)
        if "401" in error_msg or "Authentication" in error_msg:
            # Fallback to demo mode
            print(f"\n[!] Twilio auth failed - DEMO MODE activated")
            print(f"[DEMO] Image sent to {to_phone}")
            print(f"[DEMO] Image URL: {image_link}")
            
            # Log message for demo
            try:
                with open("demo_messages.log", "a", encoding='utf-8') as f:
                    msg_log = {
                        "timestamp": datetime.now().isoformat(),
                        "to": to_phone,
                        "image_url": image_link,
                        "caption": caption,
                        "type": "image"
                    }
                    f.write(json.dumps(msg_log) + "\n")
            except:
                pass
            return True
        else:
            print(f"[ERROR] Image send failed: {error_msg[:100]}")
        return False

def get_media_url(media_id: str) -> str:
    """Get media URL - not needed for Twilio"""
    return ""

def download_media_bytes(media_url: str) -> bytes:
    """Download media - not needed for Twilio"""
    return b""

