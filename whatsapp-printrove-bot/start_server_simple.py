#!/usr/bin/env python3
"""
Simple FastAPI Server Starter - No ngrok (ngrok runs separately)
"""
import os
import sys
import subprocess
import time
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from dotenv import load_dotenv

load_dotenv()

PORT = int(os.getenv("PORT", 9000))

def start_server():
    print("\n" + "="*70)
    print("  WhatsApp Printrove Bot - FastAPI Server")
    print("="*70)
    print(f"  Server Port: {PORT}")
    print("  Server URL: http://127.0.0.1:" + str(PORT))
    print("  API Docs: http://127.0.0.1:" + str(PORT) + "/docs")
    print("  Gallery: http://127.0.0.1:" + str(PORT) + "/gallery")
    print("="*70 + "\n")
    
    try:
        print("[*] Starting FastAPI server...")
        subprocess.Popen([
            sys.executable, "-m", "uvicorn",
            "app:app",
            "--host", "127.0.0.1",
            "--port", str(PORT),
            "--reload"
        ])
        
        time.sleep(2)
        print("[+] Server started!")
        print("[+] Press Ctrl+C to stop\n")
        
        # Keep the process alive
        while True:
            time.sleep(1)
    
    except KeyboardInterrupt:
        print("\n[!] Shutting down...")
        sys.exit(0)
    except Exception as e:
        print(f"[!] Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    start_server()
