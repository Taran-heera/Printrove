"""
T-Shirt Design Image Generator using OpenAI DALL-E 3
Generates professional, realistic t-shirt designs using AI
"""

import requests
from io import BytesIO
from openai import OpenAI
from utils.config import OPENAI_API_KEY

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

def generate_tshirt_design_png(prompt: str, size: str = "1024x1024") -> bytes:
    """
    Generate a realistic, professional t-shirt design using OpenAI DALL-E 3.
    
    Args:
        prompt: Design description from user
        size: Image size (1024x1024)
    
    Returns:
        PNG bytes ready to send via WhatsApp
    """
    # Professional product photography prompt engineering
    enhanced_prompt = f"""
    Create a REALISTIC, professional product photography style t-shirt design.
    
    DESIGN DESCRIPTION: {prompt}
    
    CRITICAL REQUIREMENTS:
    - Photograph of an actual laid-flat or worn t-shirt (not cartoon/illustration)
    - The design/print must be CLEARLY VISIBLE on the shirt front
    - Professional product photography lighting and shadow
    - Color-accurate, realistic fabric texture and drape
    - High-quality, commercial-ready design
    - Design must match the user's description perfectly
    - Clean background (white or minimal)
    - Print appears to be screen-printed or embroidered
    - Professional brand-level quality
    - HD, sharp, detailed, 4K quality
    
    AVOID:
    - Cartoon or illustration style
    - Blurry or low quality
    - Abstract without clear design
    - Generic patterns
    - Placeholder text or watermarks
    """
    
    try:
        # Use DALL-E 3 for best quality
        print(f"[OPENAI] Calling DALL-E 3 API with model: dall-e-3")
        print(f"[OPENAI] API Key: {OPENAI_API_KEY[:20]}...{OPENAI_API_KEY[-5:]}")
        
        response = client.images.generate(
            model="dall-e-3",
            prompt=enhanced_prompt.strip(),
            size="1024x1024",
            quality="hd",  # Use HD quality for better results
            n=1,
        )
        
        print(f"[OPENAI] OK Response received from DALL-E 3")
        
        # Get the image URL from response
        image_url = response.data[0].url
        print(f"[OPENAI] OK Image URL: {image_url[:80]}...")
        
        # Download the image as bytes
        print(f"[OPENAI] Downloading image...")
        img_response = requests.get(image_url)
        img_response.raise_for_status()
        
        print(f"[OPENAI] OK Image downloaded ({len(img_response.content)} bytes)")
        return img_response.content
        
    except Exception as e:
        print(f"[OPENAI] Error DALL-E generation: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        # Fallback to advanced PIL design if API fails
        print(f"[FALLBACK] Using advanced PIL fallback design")
        return generate_advanced_fallback_design(prompt)


def generate_advanced_fallback_design(prompt: str) -> bytes:
    """
    Advanced fallback design generator using PIL
    Creates professional-looking realistic t-shirt mockups
    """
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import hashlib
    import math
    
    width, height = 1024, 1024
    
    # Generate color palette from prompt hash
    hash_obj = hashlib.md5(prompt.encode())
    hash_hex = hash_obj.hexdigest()
    
    r = int(hash_hex[0:2], 16)
    g = int(hash_hex[2:4], 16)
    b = int(hash_hex[4:6], 16)
    
    shirt_color = (r, g, b)
    accent_color = (255 - r, 255 - g, 255 - b)
    
    # Create base with gradient background
    image = Image.new('RGB', (width, height), color=(245, 245, 245))
    draw = ImageDraw.Draw(image, 'RGBA')
    
    # Draw professional t-shirt mockup
    # Main body (3D effect with shadow)
    tshirt_top = 150
    tshirt_bottom = 900
    
    # Draw shadow for depth
    shadow_points = [
        (300, tshirt_top + 100),
        (200, tshirt_bottom),
        (824, tshirt_bottom),
        (724, tshirt_top + 100),
    ]
    draw.polygon(shadow_points, fill=(0, 0, 0, 30))
    
    # Main t-shirt body with realistic shape
    body_points = [
        (350, tshirt_top),        # left collar
        (674, tshirt_top),        # right collar
        (724, tshirt_top + 80),   # right shoulder
        (774, 250),               # right sleeve
        (800, 550),               # right arm
        (700, tshirt_bottom),     # right bottom
        (324, tshirt_bottom),     # left bottom
        (224, 550),               # left arm
        (250, 250),               # left sleeve
        (300, tshirt_top + 80),   # left shoulder
    ]
    
    draw.polygon(body_points, fill=shirt_color, outline=(0, 0, 0, 100), width=2)
    
    # Draw realistic neckline
    draw.ellipse([420, tshirt_top - 20, 604, tshirt_top + 60], 
                 fill=(50, 50, 50), outline=(0, 0, 0, 100), width=2)
    
    # Draw design area background (lighter center)
    design_area = [400, 300, 624, 750]
    draw.rectangle(design_area, fill=(255, 255, 255, 50), outline=None)
    
    # Add sophisticated design based on prompt keywords
    prompt_lower = prompt.lower()
    
    # Design generation based on keywords
    if any(word in prompt_lower for word in ['gaming', 'gamer', 'neon', 'cyber', 'tech', 'digital']):
        draw_gaming_design(draw, design_area, accent_color, shirt_color)
    
    elif any(word in prompt_lower for word in ['vintage', 'retro', 'classic', 'band', '70s', '80s', '90s']):
        draw_vintage_design(draw, design_area, accent_color, shirt_color)
    
    elif any(word in prompt_lower for word in ['geometric', 'pattern', 'abstract', 'modern', 'minimal']):
        draw_geometric_design(draw, design_area, accent_color, shirt_color)
    
    elif any(word in prompt_lower for word in ['nature', 'animal', 'forest', 'mountain', 'landscape', 'ocean']):
        draw_nature_design(draw, design_area, accent_color, shirt_color)
    
    elif any(word in prompt_lower for word in ['art', 'paint', 'artistic', 'creative', 'design']):
        draw_artistic_design(draw, design_area, accent_color, shirt_color)
    
    elif any(word in prompt_lower for word in ['sport', 'fitness', 'gym', 'athletic', 'champion']):
        draw_athletic_design(draw, design_area, accent_color, shirt_color)
    
    else:
        draw_custom_design(draw, design_area, accent_color, shirt_color, prompt)
    
    # Add prompt text at bottom with professional styling
    try:
        title_font = ImageFont.load_default()
        
        # Text background box
        text = prompt[:50].upper()
        text_bbox = draw.textbbox((0, 0), text, font=title_font)
        text_width = text_bbox[2] - text_bbox[0]
        
        box_x1 = max(100, (width - text_width - 60) // 2)
        box_y1 = 800
        box_x2 = min(924, box_x1 + text_width + 60)
        box_y2 = box_y1 + 50
        
        # Rounded rectangle effect
        draw.rectangle([box_x1, box_y1, box_x2, box_y2], fill=accent_color, outline=(0, 0, 0, 150), width=2)
        draw.text((box_x1 + 30, box_y1 + 15), text, fill=shirt_color, font=title_font)
        
    except Exception:
        pass
    
    # Add subtle texture overlay
    image = add_fabric_texture(image)
    
    # Convert to PNG bytes
    img_byte_arr = BytesIO()
    image.save(img_byte_arr, format='PNG', quality=95)
    img_byte_arr.seek(0)
    return img_byte_arr.getvalue()


def draw_gaming_design(draw, area, accent, shirt_color):
    """Draw gaming-style design with neon elements"""
    x1, y1, x2, y2 = area
    center_x, center_y = (x1 + x2) // 2, (y1 + y2) // 2
    
    # Neon frame
    draw.rectangle([x1+20, y1+20, x2-20, y2-20], outline=accent, width=3)
    
    # Neon circles
    for i, offset in enumerate([-80, 0, 80]):
        draw.ellipse([center_x - 30 + offset, center_y - 30, center_x + 30 + offset, center_y + 30], 
                    outline=accent, width=2)
        draw.ellipse([center_x - 15 + offset, center_y - 15, center_x + 15 + offset, center_y + 15], 
                    fill=accent)
    
    # Neon lines
    for i in range(3):
        y = y1 + 100 + i * 120
        draw.line([(x1 + 30, y), (x2 - 30, y)], fill=accent, width=2)


def draw_vintage_design(draw, area, accent, shirt_color):
    """Draw vintage/retro style design"""
    x1, y1, x2, y2 = area
    center_x, center_y = (x1 + x2) // 2, (y1 + y2) // 2
    
    # Concentric circles (vintage vibe)
    for radius in [120, 100, 80, 60, 40, 20]:
        draw.ellipse([center_x - radius, center_y - radius, center_x + radius, center_y + radius], 
                    outline=accent, width=2)
    
    # Star points
    for angle in range(0, 360, 72):
        import math
        rad = math.radians(angle)
        x = center_x + 100 * math.cos(rad)
        y = center_y + 100 * math.sin(rad)
        draw.line([(center_x, center_y), (x, y)], fill=accent, width=2)


def draw_geometric_design(draw, area, accent, shirt_color):
    """Draw geometric/modern design"""
    x1, y1, x2, y2 = area
    
    # Grid pattern with triangles
    step = 40
    for x in range(x1 + 20, x2 - 20, step):
        for y in range(y1 + 20, y2 - 20, step):
            if (x + y) % 80 == 0:
                draw.polygon([(x, y), (x + step, y), (x + step // 2, y + step)], 
                           fill=accent, outline=(0, 0, 0, 100))


def draw_nature_design(draw, area, accent, shirt_color):
    """Draw nature/landscape design"""
    x1, y1, x2, y2 = area
    
    # Simplified mountain peaks
    peaks = [
        [(x1 + 30, y2 - 80), (x1 + 100, y1 + 80), (x1 + 170, y2 - 80)],
        [(x1 + 150, y2 - 80), (x1 + 220, y1 + 100), (x1 + 290, y2 - 80)],
        [(x1 + 270, y2 - 80), (x1 + 340, y1 + 80), (x1 + 410, y2 - 80)],
    ]
    
    for peak in peaks:
        draw.polygon(peak, fill=accent, outline=(0, 0, 0, 100))
    
    # Sun
    draw.ellipse([x1 + 200, y1 + 20, x1 + 280, y1 + 100], fill=accent, outline=(0, 0, 0, 100), width=2)


def draw_athletic_design(draw, area, accent, shirt_color):
    """Draw athletic/sports design"""
    x1, y1, x2, y2 = area
    center_x = (x1 + x2) // 2
    
    # Chevron stripes (athletic style)
    for i in range(5):
        y = y1 + 50 + i * 100
        draw.polygon([(x1 + 50, y), (center_x - 20, y + 40), (center_x + 20, y + 40), (x2 - 50, y)], 
                    fill=accent, outline=(0, 0, 0, 100))


def draw_artistic_design(draw, area, accent, shirt_color):
    """Draw artistic/creative design"""
    x1, y1, x2, y2 = area
    center_x, center_y = (x1 + x2) // 2, (y1 + y2) // 2
    
    # Artistic splashes
    for i in range(8):
        import math
        angle = i * 45
        rad = math.radians(angle)
        
        points = []
        for j in range(6):
            r = 50 + j * 15
            x = center_x + r * math.cos(rad + j * 0.5)
            y = center_y + r * math.sin(rad + j * 0.5)
            points.append((x, y))
        
        draw.polygon(points, fill=accent, outline=None)


def draw_custom_design(draw, area, accent, shirt_color, prompt):
    """Draw custom design based on free text"""
    x1, y1, x2, y2 = area
    center_x, center_y = (x1 + x2) // 2, (y1 + y2) // 2
    
    # Professional geometric frame
    draw.rectangle([x1 + 40, y1 + 40, x2 - 40, y2 - 40], outline=accent, width=3)
    draw.rectangle([x1 + 60, y1 + 60, x2 - 60, y2 - 60], outline=accent, width=1)
    
    # Center design element
    draw.ellipse([center_x - 80, center_y - 80, center_x + 80, center_y + 80], 
                fill=accent, outline=(0, 0, 0, 100), width=2)
    draw.ellipse([center_x - 50, center_y - 50, center_x + 50, center_y + 50], 
                fill=shirt_color, outline=None)


def add_fabric_texture(image):
    """Add subtle fabric texture overlay"""
    try:
        # Apply subtle blur for fabric texture effect
        image = image.filter(ImageFilter.GaussianBlur(radius=0.5))
    except:
        pass
    
    return image



def generate_fallback_design(prompt: str) -> bytes:
    """
    Fallback design generator using PIL if API fails
    Creates a professional t-shirt design based on the prompt
    """
    from PIL import Image, ImageDraw, ImageFont
    import random
    import hashlib
    
    width, height = 1024, 1024
    
    # Generate pseudo-random colors based on prompt for variety
    hash_obj = hashlib.md5(prompt.encode())
    hash_hex = hash_obj.hexdigest()
    
    # Extract RGB values from hash
    r = int(hash_hex[0:2], 16)
    g = int(hash_hex[2:4], 16)
    b = int(hash_hex[4:6], 16)
    
    shirt_color = (r, g, b)
    shirt_outline = (max(0, r-40), max(0, g-40), max(0, b-40))
    
    # Create white background
    image = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(image)
    
    # Draw t-shirt shape
    tshirt_points = [
        (512, 100),      # top center
        (300, 280),      # left shoulder
        (250, 700),      # left sleeve
        (150, 800),      # left hand
        (300, 900),      # left waist
        (512, 980),      # bottom center
        (724, 900),      # right waist
        (874, 800),      # right hand
        (774, 700),      # right sleeve
        (724, 280),      # right shoulder
    ]
    
    draw.polygon(tshirt_points, fill=shirt_color, outline=shirt_outline, width=3)
    
    # Draw neck
    draw.ellipse([460, 70, 564, 150], fill=shirt_color, outline=shirt_outline, width=2)
    
    # Add design elements based on prompt keywords
    design_color = (255 - r, 255 - g, 255 - b)  # Contrasting color
    accent_color = ((r + 128) % 256, (g + 128) % 256, (b + 128) % 256)
    
    prompt_lower = prompt.lower()
    
    # Add geometric patterns based on keywords
    if any(word in prompt_lower for word in ['geometric', 'pattern', 'abstract', 'modern']):
        # Draw geometric shapes
        for i in range(0, 5):
            x = 350 + i * 80
            draw.polygon([(x, 350), (x+40, 350), (x+60, 420), (x+20, 420)], 
                        fill=design_color, outline=accent_color)
    
    elif any(word in prompt_lower for word in ['gaming', 'neon', 'cyber', 'tech']):
        # Draw neon-style elements
        for i in range(3):
            y = 300 + i * 150
            draw.rectangle([300, y, 724, y+60], fill=design_color, outline=accent_color, width=2)
    
    elif any(word in prompt_lower for word in ['vintage', 'retro', 'classic', 'band']):
        # Draw retro circles
        for i in range(3):
            x = 350 + i * 120
            draw.ellipse([x, 350, x+100, 450], outline=design_color, width=3)
            draw.ellipse([x+20, 370, x+80, 430], fill=accent_color)
    
    elif any(word in prompt_lower for word in ['minimal', 'simple', 'clean', 'line']):
        # Draw minimalist lines
        for i in range(5):
            y = 250 + i * 100
            draw.line([(300, y), (724, y)], fill=design_color, width=2)
    
    elif any(word in prompt_lower for word in ['nature', 'animal', 'organic', 'eco']):
        # Draw organic shapes
        for i in range(0, 360, 60):
            x = 512 + 100 * (i / 360)
            y = 450 + 50 * (i / 180)
            draw.ellipse([x-20, y-20, x+20, y+20], fill=design_color)
    
    else:
        # Default: artistic waves
        for i in range(0, 1024, 50):
            points = [(i, 400 + 50 * (j % 2)) for j in range(3)]
            draw.line(points, fill=design_color, width=3)
    
    # Add centered text with prompt
    try:
        title_font = ImageFont.load_default()
        
        # Truncate prompt for display
        display_prompt = prompt[:60] if len(prompt) > 60 else prompt
        
        # Draw text background box
        text_bbox = draw.textbbox((0, 0), display_prompt, font=title_font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        
        box_x1 = max(50, (1024 - text_width - 40) // 2)
        box_y1 = 820
        box_x2 = min(974, box_x1 + text_width + 40)
        box_y2 = box_y1 + text_height + 20
        
        draw.rectangle([box_x1, box_y1, box_x2, box_y2], fill=design_color, outline=accent_color)
        
        # Draw prompt text
        draw.text((box_x1 + 20, box_y1 + 10), display_prompt, fill=shirt_color, font=title_font)
        
    except Exception as e:
        print(f"Text rendering error: {e}")
    
    # Convert to PNG bytes
    img_byte_arr = BytesIO()
    image.save(img_byte_arr, format='PNG')
    img_byte_arr.seek(0)
    return img_byte_arr.getvalue()



