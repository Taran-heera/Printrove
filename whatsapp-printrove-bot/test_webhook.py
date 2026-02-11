#!/usr/bin/env python
"""
Test webhook locally without needing UltraMsg
"""
import sys
import os
import json

# Add current directory to path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from dotenv import load_dotenv
load_dotenv()

import requests
import asyncio
from routes.whatsapp_webhook import handle_message

print("\n" + "="*70)
print("WEBHOOK TEST - Testing message handling")
print("="*70 + "\n")

# Test data simulating what UltraMsg sends
test_messages = [
    {
        "test_name": "Simple Text Message",
        "phone": "+919876543210",
        "text": "a cool cat wearing sunglasses"
    },
    {
        "test_name": "With Special Characters",
        "phone": "+919876543210",
        "text": "design a t-shirt with a 🎨 creative pattern"
    }
]

async def test_webhook():
    """Test the message handler directly"""
    
    for test in test_messages:
        print(f"\n[TEST] {test['test_name']}")
        print(f"  Phone: {test['phone']}")
        print(f"  Message: {test['text']}")
        print(f"  Status: Running...\n")
        
        try:
            await handle_message(test['phone'], test['text'])
            print(f"  ✓ SUCCESS: Message processed")
        except Exception as e:
            print(f"  ✗ ERROR: {str(e)}")
            import traceback
            traceback.print_exc()
        
        print("")

# Test HTTP webhook endpoint
def test_http_webhook():
    """Test via HTTP POST"""
    
    print("\n" + "-"*70)
    print("TESTING HTTP WEBHOOK ENDPOINT")
    print("-"*70 + "\n")
    
    webhook_data = {
        "chatId": "+919876543210",
        "body": "design a cool tshirt with a dragon"
    }
    
    print(f"POST http://127.0.0.1:9000/webhook/whatsapp")
    print(f"Data: {json.dumps(webhook_data, indent=2)}\n")
    
    try:
        response = requests.post(
            "http://127.0.0.1:9000/webhook/whatsapp",
            json=webhook_data,
            timeout=30
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        print(f"Headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            print(f"\n✓ SUCCESS: Webhook endpoint is working!")
        else:
            print(f"\n✗ ERROR: Unexpected status code {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print(f"✗ ERROR: Cannot connect to http://127.0.0.1:9000")
        print(f"  Make sure the server is running!")
    except Exception as e:
        print(f"✗ ERROR: {str(e)}")

if __name__ == "__main__":
    print("Testing webhook message handling...\n")
    
    # Test async handler
    print("1. Testing async message handler:")
    print("-" * 70)
    asyncio.run(test_webhook())
    
    # Test HTTP endpoint
    print("\n2. Testing HTTP webhook endpoint:")
    test_http_webhook()
    
    print("\n" + "="*70)
    print("TEST COMPLETE")
    print("="*70 + "\n")
    print("If you see ✓ SUCCESS above, the bot is working correctly!")
    print("If you see ✗ ERROR, there's an issue to fix.\n")
