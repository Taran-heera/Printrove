"""
Design logging utility - tracks all generated t-shirt designs
"""
import json
from pathlib import Path
from datetime import datetime

# Get base directory
BASE_DIR = Path(__file__).parent

# Track generated designs
DESIGNS_LOG_FILE = BASE_DIR / "designs_log.json"


def log_design(design_id: str, prompt: str, image_url: str, phone: str = ""):
    """Log generated design to JSON file for gallery"""
    try:
        if DESIGNS_LOG_FILE.exists():
            with open(DESIGNS_LOG_FILE, 'r') as f:
                designs = json.load(f)
        else:
            designs = []
        
        design = {
            "id": design_id,
            "prompt": prompt,
            "image_url": image_url,
            "phone": phone,
            "timestamp": datetime.now().isoformat()
        }
        
        designs.insert(0, design)  # Add to top
        designs = designs[:100]  # Keep last 100 designs
        
        with open(DESIGNS_LOG_FILE, 'w') as f:
            json.dump(designs, f, indent=2)
    except Exception as e:
        print(f"[LOG] Error logging design: {e}")


def get_designs():
    """Get all logged designs"""
    try:
        if DESIGNS_LOG_FILE.exists():
            with open(DESIGNS_LOG_FILE, 'r') as f:
                return json.load(f)
    except Exception as e:
        print(f"[LOG] Error reading designs: {e}")
    return []
