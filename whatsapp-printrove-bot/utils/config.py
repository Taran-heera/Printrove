import os
from dotenv import load_dotenv

load_dotenv()

def must_get(name: str) -> str:
    v = os.getenv(name)
    if not v:
        raise RuntimeError(f"Missing required env var: {name}")
    return v

PORT = int(os.getenv("PORT", "9000"))
PUBLIC_BASE_URL = must_get("PUBLIC_BASE_URL").rstrip("/")

# UltraMsg WhatsApp
ULTRAMSG_TOKEN = must_get("ULTRAMSG_TOKEN")
ULTRAMSG_INSTANCE_ID = must_get("ULTRAMSG_INSTANCE_ID")

# Twilio WhatsApp (DISABLED - Replaced with UltraMsg)
# TWILIO_ACCOUNT_SID = must_get("TWILIO_ACCOUNT_SID")
# TWILIO_AUTH_TOKEN = must_get("TWILIO_AUTH_TOKEN")
# TWILIO_WHATSAPP_NUMBER = must_get("TWILIO_WHATSAPP_NUMBER")

# OpenAI API for DALL-E image generation
OPENAI_API_KEY = must_get("OPENAI_API_KEY")

PRINTROVE_TOKEN = os.getenv("PRINTROVE_TOKEN", "")
PRINTROVE_EMAIL = os.getenv("PRINTROVE_EMAIL", "")
PRINTROVE_PASSWORD = os.getenv("PRINTROVE_PASSWORD", "")

PRINTROVE_PRODUCT_ID = int(os.getenv("PRINTROVE_PRODUCT_ID", "0"))
PRINTROVE_VARIANT_ID = int(os.getenv("PRINTROVE_VARIANT_ID", "0"))
PRINTROVE_COURIER_ID = int(os.getenv("PRINTROVE_COURIER_ID", "0"))

DEFAULT_RETAIL_PRICE = float(os.getenv("DEFAULT_RETAIL_PRICE", "599"))
DEFAULT_COD = os.getenv("DEFAULT_COD", "true").lower() == "true"
