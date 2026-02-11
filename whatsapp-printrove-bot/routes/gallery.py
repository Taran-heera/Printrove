"""
Gallery & Dashboard routes for viewing generated designs
"""

from fastapi import APIRouter
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import os
import json
from datetime import datetime
from utils.design_logger import get_designs

router = APIRouter(prefix="/gallery")

# Get base directory
BASE_DIR = Path(__file__).parent.parent


@router.get("", response_class=HTMLResponse)
async def gallery():
    """Interactive gallery of generated t-shirt designs"""
    designs = get_designs()
    
    designs_html = ""
    for design in designs:
        timestamp = design.get("timestamp", "")
        try:
            dt = datetime.fromisoformat(timestamp)
            time_str = dt.strftime("%b %d, %I:%M %p")
        except:
            time_str = timestamp
        
        designs_html += f"""
        <div class="design-card">
            <div class="design-image">
                <img src="{design['image_url']}" alt="{design['prompt']}" loading="lazy" onclick="openImage('{design['image_url']}')">
            </div>
            <div class="design-info">
                <p class="prompt"><strong>Prompt:</strong> {design['prompt']}</p>
                <p class="time">🕐 {time_str}</p>
                <p class="id">ID: {design['id']}</p>
            </div>
        </div>
        """
    
    if not designs:
        designs_html = '<p style="text-align: center; color: #999; padding: 40px;">No designs generated yet. Send a message to the bot to create designs!</p>'
    
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>T-Shirt Design Gallery</title>
        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}
            
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }}
            
            .container {{
                max-width: 1200px;
                margin: 0 auto;
            }}
            
            header {{
                background: white;
                padding: 30px;
                border-radius: 15px;
                margin-bottom: 30px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            }}
            
            h1 {{
                color: #333;
                font-size: 32px;
                margin-bottom: 10px;
            }}
            
            .subtitle {{
                color: #666;
                font-size: 16px;
                margin-bottom: 20px;
            }}
            
            .stats {{
                display: flex;
                gap: 30px;
                margin-top: 20px;
                padding-top: 20px;
                border-top: 1px solid #eee;
            }}
            
            .stat {{
                display: flex;
                flex-direction: column;
            }}
            
            .stat-value {{
                font-size: 28px;
                font-weight: bold;
                color: #667eea;
            }}
            
            .stat-label {{
                font-size: 14px;
                color: #999;
                margin-top: 5px;
            }}
            
            .gallery {{
                display: grid;
                grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
                gap: 20px;
                margin-bottom: 40px;
            }}
            
            .design-card {{
                background: white;
                border-radius: 12px;
                overflow: hidden;
                box-shadow: 0 5px 20px rgba(0,0,0,0.1);
                transition: transform 0.3s, box-shadow 0.3s;
                cursor: pointer;
            }}
            
            .design-card:hover {{
                transform: translateY(-5px);
                box-shadow: 0 15px 40px rgba(0,0,0,0.2);
            }}
            
            .design-image {{
                width: 100%;
                aspect-ratio: 1;
                background: #f5f5f5;
                display: flex;
                align-items: center;
                justify-content: center;
                overflow: hidden;
            }}
            
            .design-image img {{
                width: 100%;
                height: 100%;
                object-fit: cover;
                transition: transform 0.3s;
            }}
            
            .design-card:hover .design-image img {{
                transform: scale(1.05);
            }}
            
            .design-info {{
                padding: 15px;
            }}
            
            .prompt {{
                font-size: 14px;
                color: #333;
                margin-bottom: 10px;
                line-height: 1.4;
            }}
            
            .prompt strong {{
                color: #667eea;
            }}
            
            .time {{
                font-size: 12px;
                color: #999;
                margin-bottom: 5px;
            }}
            
            .id {{
                font-size: 11px;
                color: #bbb;
            }}
            
            .modal {{
                display: none;
                position: fixed;
                z-index: 1000;
                left: 0;
                top: 0;
                width: 100%;
                height: 100%;
                background: rgba(0,0,0,0.8);
            }}
            
            .modal.active {{
                display: flex;
                align-items: center;
                justify-content: center;
            }}
            
            .modal-content {{
                max-width: 90vw;
                max-height: 90vh;
                position: relative;
            }}
            
            .modal-content img {{
                width: 100%;
                height: 100%;
                object-fit: contain;
            }}
            
            .close {{
                position: absolute;
                right: 20px;
                top: 20px;
                color: white;
                font-size: 40px;
                font-weight: bold;
                cursor: pointer;
                background: rgba(0,0,0,0.5);
                width: 50px;
                height: 50px;
                display: flex;
                align-items: center;
                justify-content: center;
                border-radius: 50%;
            }}
            
            .close:hover {{
                background: rgba(0,0,0,0.8);
            }}
            
            footer {{
                text-align: center;
                color: white;
                padding: 20px;
                font-size: 14px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>🎨 T-Shirt Design Gallery</h1>
                <p class="subtitle">AI-Generated Designs from WhatsApp Bot</p>
                <div class="stats">
                    <div class="stat">
                        <div class="stat-value">{len(designs)}</div>
                        <div class="stat-label">Designs Generated</div>
                    </div>
                    <div class="stat">
                        <div class="stat-value">Live</div>
                        <div class="stat-label">Bot Status</div>
                    </div>
                </div>
            </header>
            
            <div class="gallery">
                {designs_html}
            </div>
            
            <footer>
                <p>🚀 WhatsApp Printrove Bot | Powered by UltraMsg & OpenAI DALL-E</p>
                <p style="margin-top: 10px; font-size: 12px; opacity: 0.8;">
                    Send a message to the bot to generate new designs • Refresh this page to see updates
                </p>
            </footer>
        </div>
        
        <div id="imageModal" class="modal">
            <div class="modal-content">
                <span class="close" onclick="closeImage()">&times;</span>
                <img id="modalImage" src="" alt="Design">
            </div>
        </div>
        
        <script>
            function openImage(url) {{
                document.getElementById('imageModal').classList.add('active');
                document.getElementById('modalImage').src = url;
            }}
            
            function closeImage() {{
                document.getElementById('imageModal').classList.remove('active');
            }}
            
            // Close modal when clicking outside image
            document.getElementById('imageModal').addEventListener('click', function(e) {{
                if (e.target === this) {{
                    closeImage();
                }}
            }});
            
            // Auto-refresh every 3 seconds
            setInterval(function() {{
                location.reload();
            }}, 3000);
        </script>
    </body>
    </html>
    """
    
    return html


@router.get("/api", response_class=JSONResponse)
async def gallery_api():
    """API endpoint to get all designs as JSON"""
    designs = get_designs()
    return {
        "total": len(designs),
        "designs": designs
    }


@router.get("/latest", response_class=JSONResponse)
async def latest_design():
    """Get the latest generated design"""
    designs = get_designs()
    if designs:
        return designs[0]
    return {"error": "No designs yet"}
