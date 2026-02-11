"""
WhatsApp Service - UltraMsg Integration
Handles sending text and image messages via WhatsApp
"""

import os
import requests
from typing import Optional

# Initialize UltraMsg credentials
ULTRAMSG_TOKEN = os.getenv("ULTRAMSG_TOKEN")
ULTRAMSG_INSTANCE_ID = os.getenv("ULTRAMSG_INSTANCE_ID")

if not ULTRAMSG_TOKEN or not ULTRAMSG_INSTANCE_ID:
    raise RuntimeError("Missing ULTRAMSG_TOKEN or ULTRAMSG_INSTANCE_ID environment variables")

ULTRAMSG_API_BASE = f"https://api.ultramsg.com/{ULTRAMSG_INSTANCE_ID}"


def send_text(to_phone: str, message: str) -> dict:
    """
    Send a WhatsApp text message via UltraMsg
    
    Args:
        to_phone: Recipient phone number (with country code, format: +country_code_phone or just phone)
        message: Message text to send
    
    Returns:
        dict: Response from UltraMsg API
    """
    try:
        # Clean up phone number for UltraMsg (remove whatsapp: prefix if present)
        phone = to_phone.replace("whatsapp:", "").strip()
        if not phone.startswith("+"):
            phone = "+" + phone
        
        url = f"{ULTRAMSG_API_BASE}/messages/chat"
        
        # UltraMsg API requires token as GET parameter
        params = {
            "token": ULTRAMSG_TOKEN
        }
        
        payload = {
            "to": phone,
            "body": message,
            "priority": "10"
        }
        
        print(f"[ULTRAMSG-DEBUG] Sending to {phone}")
        print(f"[ULTRAMSG-DEBUG] URL: {url}")
        
        response = requests.post(url, params=params, json=payload, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        success = result.get('success', False)
        
        print(f"[ULTRAMSG-DEBUG] Full Response: {result}")
        print(f"[ULTRAMSG] Text sent to {phone} | Success: {success}")
        
        return {
            "status": "success" if success else "failed",
            "message_id": result.get("id_message", ""),
            "raw": result
        }
    
    except requests.exceptions.RequestException as e:
        print(f"[ULTRAMSG ERROR] Failed to send text to {to_phone}: {str(e)}")
        raise
    except Exception as e:
        print(f"[ULTRAMSG ERROR] Unexpected error: {str(e)}")
        raise
    except Exception as e:
        print(f"[ULTRAMSG ERROR] Unexpected error sending text to {to_phone}: {str(e)}")
        raise


def send_image(to_phone: str, image_url: str, caption: str = "") -> dict:
    """
    Send a WhatsApp image message via UltraMsg
    
    Args:
        to_phone: Recipient phone number (with country code)
        image_url: URL of the image to send
        caption: Optional caption for the image
    
    Returns:
        dict: Response from UltraMsg API
    """
    try:
        # Clean up phone number for UltraMsg
        phone = to_phone.replace("whatsapp:", "").strip()
        if not phone.startswith("+"):
            phone = "+" + phone
        
        url = f"{ULTRAMSG_API_BASE}/messages/image"
        
        # UltraMsg API requires token as GET parameter
        params = {
            "token": ULTRAMSG_TOKEN
        }
        
        payload = {
            "to": phone,
            "image": image_url,
            "caption": caption if caption else " ",
            "priority": "10"
        }
        
        print(f"[ULTRAMSG-DEBUG] Sending image to {phone}")
        print(f"[ULTRAMSG-DEBUG] URL: {url}")
        print(f"[ULTRAMSG-DEBUG] Image URL: {image_url}")
        
        response = requests.post(url, params=params, json=payload, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        success = result.get('success', False)
        
        print(f"[ULTRAMSG-DEBUG] Full Response: {result}")
        print(f"[ULTRAMSG] Image sent to {phone} | Success: {success}")
        
        return {
            "status": "success" if success else "failed",
            "message_id": result.get("id_message", ""),
            "raw": result
        }
    
    except requests.exceptions.RequestException as e:
        print(f"[ULTRAMSG ERROR] Failed to send image to {to_phone}: {str(e)}")
        raise
    except Exception as e:
        print(f"[ULTRAMSG ERROR] Unexpected error: {str(e)}")
        raise

