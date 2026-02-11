#!/usr/bin/env python
"""
WhatsApp Printrove Bot - Quick Server Starter
"""
import os
import sys
import subprocess
import time

bot_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(bot_dir)
sys.path.insert(0, bot_dir)

# Kill any existing Python processes on port 8000
print("[*] Checking for existing server on port 8000...")
os.system("netstat -ano | findstr :8000 | for /f \"tokens=5\" %a in ('findstr \"LISTENING\"') do taskkill /PID %a /F 2>nul")
time.sleep(1)

print("\n[*] WhatsApp Printrove Bot - FastAPI Server")
print("=" * 70)
print("\n[*] Starting server on http://127.0.0.1:8000")
print("\n[*] Endpoints:")
print("  GET  /health                - Health check")
print("  GET  /webhook/whatsapp      - Webhook verification (UltraMsg)")
print("  POST /webhook/whatsapp      - Receive WhatsApp messages")
print("\n[*] API Documentation: http://127.0.0.1:8000/docs")
print("\n[*] Press Ctrl+C to stop\n")
print("=" * 70 + "\n")

# Run uvicorn with specific host/port
os.system("uvicorn app:app --host 127.0.0.1 --port 8000")
