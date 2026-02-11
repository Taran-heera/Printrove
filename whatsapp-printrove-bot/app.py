import os
import sys

# Load environment variables FIRST - before any other imports
from dotenv import load_dotenv
load_dotenv()

# Add the current directory to the path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from routes.whatsapp_webhook import router as whatsapp_router
from routes.gallery import router as gallery_router
from routes.health import router as health_router

app = FastAPI(title="WhatsApp to AI to Printrove Bot")

# Create static/designs directory if it doesn't exist
static_dir = os.path.join(current_dir, "static")
if os.path.exists(static_dir):
    # Serve generated images publicly: /static/designs/<file>.png
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

app.include_router(health_router)
app.include_router(gallery_router)
app.include_router(whatsapp_router)
