#!/usr/bin/env python
"""
Complete UltraMsg Account Verification
Diagnoses exactly what's wrong with your UltraMsg configuration
"""
import sys
import os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

ULTRAMSG_TOKEN = os.getenv("ULTRAMSG_TOKEN")
ULTRAMSG_INSTANCE_ID = os.getenv("ULTRAMSG_INSTANCE_ID")

print("\n" + "="*70)
print("ULTRAMSG ACCOUNT VERIFICATION SCRIPT")
print("="*70)

if not ULTRAMSG_TOKEN or not ULTRAMSG_INSTANCE_ID:
    print("\n[ERROR] Missing required environment variables:")
    print(f"  ULTRAMSG_TOKEN: {'✗ MISSING' if not ULTRAMSG_TOKEN else '✓ SET'}")
    print(f"  ULTRAMSG_INSTANCE_ID: {'✗ MISSING' if not ULTRAMSG_INSTANCE_ID else '✓ SET'}")
    print("\nPlease update your .env file with correct values.")
    print("="*70 + "\n")
    sys.exit(1)

print(f"\n[1] Checking Environment Variables...")
print(f"    ULTRAMSG_TOKEN: {'✓' if ULTRAMSG_TOKEN else '✗'}")
print(f"    ULTRAMSG_INSTANCE_ID: {ULTRAMSG_INSTANCE_ID}")

print(f"\n[2] Testing UltraMsg API Connection...")
try:
    ULTRAMSG_API_BASE = f"https://api.ultramsg.com/{ULTRAMSG_INSTANCE_ID}"
    
    # Test basic API connection with status check
    test_url = f"{ULTRAMSG_API_BASE}/instance/status"
    
    response = requests.get(test_url, params={"token": ULTRAMSG_TOKEN}, timeout=10)
    
    if response.status_code == 200:
        result = response.json()
        print(f"    API Connection: ✓ WORKING")
        print(f"    Response: {result}")
        
        # Check instance status
        if result.get("success"):
            status = result.get("data", {}).get("status", "unknown")
            print(f"    Instance Status: {status}")
        else:
            print(f"    Instance Error: {result.get('message', 'Unknown error')}")
    else:
        print(f"    API Connection: ✗ FAILED (HTTP {response.status_code})")
        print(f"    Response: {response.text[:200]}")
        
except requests.exceptions.Timeout:
    print(f"    API Connection: ✗ TIMEOUT (Taking too long)")
except requests.exceptions.RequestException as e:
    print(f"    API Connection: ✗ FAILED")
    print(f"    Error: {str(e)[:200]}")
except Exception as e:
    print(f"    API Connection: ✗ ERROR")
    print(f"    Error: {str(e)[:200]}")

print(f"\n[3] Test Message Sending (Dry Run)...")
try:
    test_url = f"{ULTRAMSG_API_BASE}/messages/chat"
    
    payload = {
        "token": ULTRAMSG_TOKEN,
        "to": "+919999999999",  # Test number (replace with real for actual test)
        "body": "Test message from verification script",
        "priority": "10"
    }
    
    print(f"    API Endpoint: {test_url}")
    print(f"    Payload: {{'to': '+919999999999', 'body': 'Test message', ...}}")
    print(f"    Status: Ready to send (configure with real phone number)")
    
except Exception as e:
    print(f"    Error: {str(e)[:200]}")

print(f"\n[4] Configuration Summary:")
print(f"    API Base: {ULTRAMSG_API_BASE}")
print(f"    Token: {ULTRAMSG_TOKEN[:10]}... (masked)")
print(f"    Instance ID: {ULTRAMSG_INSTANCE_ID}")

print(f"\n" + "="*70)
print("NEXT STEPS:")
print("="*70)
print(f"\n1. Verify UltraMsg Instance:")
print(f"   - Go to: https://ultramsg.com/dashboard")
print(f"   - Check Instance ID: {ULTRAMSG_INSTANCE_ID}")
print(f"   - Check Auth Token is correct")

print(f"\n2. Configure WhatsApp:")
print(f"   - Link your WhatsApp Business Account")
print(f"   - Get QR code from UltraMsg dashboard")
print(f"   - Scan with WhatsApp on your phone")
print(f"   - Authorize the instance")

print(f"\n3. Test Sending Messages:")
print(f"   - Update phone number with yours (+country_code_number)")
print(f"   - Run: python verify_ultramsg_account.py")
print(f"   - Check UltraMsg dashboard for message logs")

print(f"\n4. Setup Webhook:")
print(f"   - In UltraMsg dashboard under 'Instance Settings'")
print(f"   - Set webhook URL to: http://your-domain/webhook/whatsapp")
print(f"   - Use ngrok if testing locally")

print(f"\n5. Common Issues:")
print(f"   - Invalid Token: Double-check token from dashboard")
print(f"   - Invalid Instance: Ensure instance ID is correct")
print(f"   - WhatsApp Not Linked: Scan QR code from dashboard")
print(f"   - Rate Limiting: Wait before sending many messages")

print(f"\n" + "="*70 + "\n")
