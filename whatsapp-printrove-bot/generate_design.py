#!/usr/bin/env python
"""
Interactive T-Shirt Design Generator
Test any prompt directly from command line
"""
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from dotenv import load_dotenv
from services.openai_image_service import generate_tshirt_design_png
from utils.files import save_png_bytes
import time

load_dotenv()

def main():
    print("\n" + "="*70)
    print("INTERACTIVE T-SHIRT DESIGN GENERATOR")
    print("="*70)
    print("\nEnter design prompts to generate t-shirt designs")
    print("Commands:")
    print("  - Type a design prompt (e.g., 'gaming design')")
    print("  - Type 'exit' to quit")
    print("  - Type 'list' to see theme keywords")
    print("-"*70)
    
    themes = {
        "gaming": ["gaming", "neon", "cyber", "tech", "digital", "video game"],
        "retro": ["vintage", "retro", "classic", "band", "80s", "90s"],
        "minimal": ["minimal", "simple", "clean", "line", "minimalist"],
        "nature": ["nature", "animal", "organic", "eco", "green"],
        "geometric": ["geometric", "pattern", "abstract", "modern"]
    }
    
    design_count = 0
    
    while True:
        try:
            user_input = input("\n[PROMPT] Enter design or command: ").strip()
            
            if not user_input:
                print("  Please enter something!")
                continue
            
            if user_input.lower() == 'exit':
                print(f"\n✓ Generated {design_count} designs")
                print(f"✓ Saved to: static/designs/")
                print("\n" + "="*70)
                break
            
            if user_input.lower() == 'list':
                print("\nTheme Keywords:")
                for theme, keywords in themes.items():
                    print(f"  {theme.upper()}: {', '.join(keywords)}")
                print("\nTip: Use these keywords for better results!")
                continue
            
            print(f"\n[GENERATING] Processing: '{user_input}'")
            print("  [Step 1] Generating design...")
            
            start_time = time.time()
            png_bytes = generate_tshirt_design_png(user_input)
            gen_time = time.time() - start_time
            
            print(f"  [Step 2] Saving design...")
            rel_path = save_png_bytes(png_bytes)
            
            file_size = len(png_bytes) / 1024
            design_count += 1
            
            print(f"\n  SUCCESS! Design #{design_count} created")
            print(f"  Location: {rel_path}")
            print(f"  Size: {file_size:.1f} KB")
            print(f"  Time: {gen_time:.1f}s")
            
            # Identify theme
            prompt_lower = user_input.lower()
            detected_theme = "custom"
            for theme, keywords in themes.items():
                if any(k in prompt_lower for k in keywords):
                    detected_theme = theme
                    break
            print(f"  Theme: {detected_theme.upper()}")
            
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"  ERROR: {str(e)}")
            print("  Tip: Try a different prompt")

if __name__ == "__main__":
    main()
