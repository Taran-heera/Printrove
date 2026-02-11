#!/usr/bin/env python3
"""
Test different parameter names for UltraMsg token
"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

ULTRAMSG_TOKEN = os.getenv("ULTRAMSG_TOKEN")
ULTRAMSG_INSTANCE_ID = os.getenv("ULTRAMSG_INSTANCE_ID")

ULTRAMSG_API_BASE = f"https://api.ultramsg.com/{ULTRAMSG_INSTANCE_ID}"

# Test different parameter names
test_cases = [
    ("token", {"token": ULTRAMSG_TOKEN}),
    ("apikey", {"apikey": ULTRAMSG_TOKEN}),
    ("key", {"key": ULTRAMSG_TOKEN}),
    ("auth_token", {"auth_token": ULTRAMSG_TOKEN}),
    ("access_token", {"access_token": ULTRAMSG_TOKEN}),
]

url = f"{ULTRAMSG_API_BASE}/messages/chat"
payload = {
    "to": "+919876543210",
    "body": "Test message"
}

for param_name, params in test_cases:
    print(f"\nTesting with parameter: {param_name}")
    print(f"  Params: {params}")
    
    try:
        response = requests.post(url, params=params, json=payload, timeout=30)
        result = response.json()
        print(f"  Response: {result}")
        
        if result.get('success'):
            print(f"  ✓ SUCCESS! Use: {param_name}")
            break
    except Exception as e:
        print(f"  Error: {str(e)}")
