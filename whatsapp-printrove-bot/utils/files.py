import os
import uuid

DESIGNS_DIR = os.path.join("static", "designs")

def ensure_dirs():
    os.makedirs(DESIGNS_DIR, exist_ok=True)

def save_png_bytes(png_bytes: bytes) -> str:
    """
    Saves bytes into static/designs and returns the relative web path.
    """
    ensure_dirs()
    filename = f"{uuid.uuid4().hex}.png"
    path = os.path.join(DESIGNS_DIR, filename)
    with open(path, "wb") as f:
        f.write(png_bytes)
    # web path relative to server root
    return f"/static/designs/{filename}"
