#!/usr/bin/env python3
"""
WhatsApp Printrove Bot - Twilio Sandbox Server
Runs FastAPI server with ngrok tunnel for webhook callbacks
"""

import os
import sys
import subprocess
import time
import signal
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

PORT = int(os.getenv('PORT', 9000))
SANDBOX_NUMBER = os.getenv('TWILIO_SANDBOX_NUMBER', '8838228729')
TWILIO_WHATSAPP_NUMBER = os.getenv('TWILIO_WHATSAPP_NUMBER', '+14155238886')

def print_header():
    print(""\"

   WhatsApp Printrove Bot - Twilio Sandbox Server          

    \""")
    print(f" Twilio Sandbox Number: {SANDBOX_NUMBER}")
    print(f" WhatsApp Bot Number: {TWILIO_WHATSAPP_NUMBER}")
    print(f" Server Port: {PORT}")
    print(f" Webhook URL: Will be displayed once ngrok starts")
    print("")

def start_server():
    print_header()
    
    try:
        print(" Starting FastAPI server...")
        subprocess.Popen([
            sys.executable, '-m', 'uvicorn',
            'app:app',
            '--host', '127.0.0.1',
            '--port', str(PORT),
            '--reload'
        ])
        
        time.sleep(2)
        print(f" Server started on http://127.0.0.1:{PORT}")
        print(f" Health check: http://127.0.0.1:{PORT}/health")
        print("")
        
        # Optional: Start ngrok tunnel
        ngrok_path = Path(__file__).parent.parent / 'ngrok.exe'
        if ngrok_path.exists():
            print(" Starting ngrok tunnel...")
            ngrok_process = subprocess.Popen([
                str(ngrok_path),
                'http', str(PORT)
            ])
            
            time.sleep(3)
            print(" ngrok tunnel started")
            print("")
            print(" Next steps:")
            print(f"1. Send: 'join {SANDBOX_NUMBER}' to {TWILIO_WHATSAPP_NUMBER} on WhatsApp")
            print("2. Then message the sandbox number to start interacting")
            print("")
            print(" Database: db.sqlite3")
            print(" Logs: Check console output above")
            print("")
            
            # Keep server running
            try:
                ngrok_process.wait()
            except KeyboardInterrupt:
                print("\n\n Shutting down server...")
                ngrok_process.terminate()
        else:
            print("  ngrok.exe not found. Running server without tunnel.")
            print("To use ngrok tunneling, place ngrok.exe in parent directory.")
            print("")
            print(f"Local server running at http://127.0.0.1:{PORT}")
            
            # Keep server running
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\n\n Shutting down server...")
    
    except Exception as e:
        print(f" Error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    start_server()
