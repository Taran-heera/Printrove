#!/usr/bin/env python3
"""
WhatsApp Printrove Bot - UltraMsg Server
Runs FastAPI server with ngrok tunnel for webhook callbacks
"""

import os
import sys
import subprocess
import time
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

PORT = int(os.getenv("PORT", 9000))
ULTRAMSG_INSTANCE_ID = os.getenv("ULTRAMSG_INSTANCE_ID", "instance161655")

def print_header():
    print("\n" + "="*70)
    print("  WhatsApp Printrove Bot - UltraMsg Server")
    print("="*70)
    print(f"  Instance ID: {ULTRAMSG_INSTANCE_ID}")
    print(f"  Server Port: {PORT}")
    print("="*70 + "\n")

def start_server():
    print_header()
    
    try:
        print("[*] Starting FastAPI server on port " + str(PORT) + "...")
        server_process = subprocess.Popen([
            sys.executable, "-m", "uvicorn",
            "app:app",
            "--host", "127.0.0.1",
            "--port", str(PORT),
            "--reload"
        ])
        
        time.sleep(2)
        print("[+] Server started at http://127.0.0.1:" + str(PORT))
        print("[+] Health check: http://127.0.0.1:" + str(PORT) + "/health")
        print("")
        
        import shutil
        ngrok_exe = Path(__file__).parent.parent / "ngrok.exe"
        if ngrok_exe.exists():
            ngrok_path = str(ngrok_exe)
        else:
            ngrok_cmd = shutil.which("ngrok")
            ngrok_path = ngrok_cmd
        if ngrok_path:
            print("[*] Starting ngrok tunnel...")
            ngrok_process = subprocess.Popen(
                [ngrok_path, "http", str(PORT)],
                cwd=str(Path(__file__).parent),
            )
            
            time.sleep(3)
            print("[+] ngrok tunnel started!")
            print("")
            print("[!] NEXT STEPS:")
            print(f"    1. Go to UltraMsg Dashboard: https://ultramsg.com/dashboard")
            print(f"    2. In Settings → Webhooks, set URL to your ngrok endpoint")
            print(f"    3. Open WhatsApp and message the bot number")
            print(f"    4. Start chatting!")
            print("")
            
            try:
                ngrok_process.wait()
            except KeyboardInterrupt:
                print("\n[!] Shutting down...")
                ngrok_process.terminate()
                server_process.terminate()
        else:
            print("[!] ngrok.exe not found - running without tunnel")
            print(f"[+] Local server at http://127.0.0.1:{PORT}")
            print("[!] To use ngrok, download from https://ngrok.com/download")
            print("")
            
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\n[!] Shutting down...")
                server_process.terminate()
    
    except Exception as e:
        print(f"[!] Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    start_server()
