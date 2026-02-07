"""
Alternative T-Shirt Design Generator using Stable Diffusion
FREE alternative to DALL-E when billing is exceeded
No API keys or credits needed!
"""

import requests
from io import BytesIO

def generate_with_stable_diffusion(prompt: str) -> bytes:
    """
    Generate t-shirt design using Stable Diffusion API (free tier)
    Returns PNG bytes
    """
    
    # Enhance prompt for realistic t-shirt product photos
    enhanced_prompt = f"""
    Professional product photography of a realistic t-shirt with {prompt}.
    The t-shirt has the design clearly visible on the front.
    Professional studio lighting, high quality, HD, 4K, commercial product photo.
    Clean white background. The design is screen-printed and looks professional.
    {prompt}
    """
    
    try:
        # Using Stability AI's free API (first 25 images free per month)
        # Alternative: Use Hugging Face Spaces (completely free)
        print("Using Hugging Face Spaces inference (free)...")
        
        # This uses Hugging Face's free inference API
        import os
        from dotenv import load_dotenv
        load_dotenv()
        
        hf_token = os.getenv("HUGGING_FACE_TOKEN", "")
        if not hf_token:
            raise ValueError("HUGGING_FACE_TOKEN not configured. Add it to .env")
            
        api_url = "https://api-inference.huggingface.co/models/runwayml/stable-diffusion-v1-5"
        headers = {"Authorization": f"Bearer {hf_token}"}
        
        payload = {
            "inputs": enhanced_prompt,
            "parameters": {
                "guidance_scale": 7.5,
                "num_inference_steps": 50,
            }
        }
        
        response = requests.post(api_url, headers=headers, json=payload, timeout=60)
        
        if response.status_code == 200:
            return response.content
        else:
            print(f"API Error: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"Stable Diffusion error: {e}")
        return None


def generate_with_huggingface_local(prompt: str) -> bytes:
    """
    Generate using local Hugging Face Diffusers (completely free, runs locally)
    Requires: pip install diffusers transformers torch
    """
    try:
        print("Loading Stable Diffusion model locally (first run ~2GB download)...")
        
        from diffusers import StableDiffusionPipeline
        import torch
        
        # Load model
        pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float32
        )
        pipe = pipe.to("cpu")  # Use GPU if available: .to("cuda")
        
        # Enhanced prompt
        enhanced_prompt = f"""
        Realistic professional t-shirt product photo with {prompt} design.
        High quality, HD, studio lighting, clean background.
        """
        
        # Generate
        print("Generating image...")
        image = pipe(enhanced_prompt, num_inference_steps=50, guidance_scale=7.5).images[0]
        
        # Convert to PNG bytes
        img_byte_arr = BytesIO()
        image.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        
        return img_byte_arr.getvalue()
        
    except Exception as e:
        print(f"Local generation error: {e}")
        return None


if __name__ == "__main__":
    print("\n" + "="*60)
    print("STABLE DIFFUSION T-SHIRT GENERATOR (FREE)")
    print("="*60)
    
    test_prompts = [
        "cool gaming neon design",
        "retro vintage band poster",
        "minimalist geometric pattern"
    ]
    
    for prompt in test_prompts:
        print(f"\n[GENERATING] {prompt}")
        
        # Try online API first
        png = generate_with_stable_diffusion(prompt)
        
        if png:
            print(f"  ✓ Generated! Size: {len(png)/1024:.1f} KB")
        else:
            print(f"  ✗ Failed - try local generation")
            print(f"  Run: pip install diffusers transformers torch")
