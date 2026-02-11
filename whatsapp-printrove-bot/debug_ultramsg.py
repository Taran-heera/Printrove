#!/usr/bin/env python3
"""
Debug UltraMsg API responses directly
"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

ULTRAMSG_TOKEN = os.getenv("ULTRAMSG_TOKEN")
ULTRAMSG_INSTANCE_ID = os.getenv("ULTRAMSG_INSTANCE_ID")

print(f"Token: {ULTRAMSG_TOKEN[:10]}..." if ULTRAMSG_TOKEN else "NO TOKEN")
print(f"Instance: {ULTRAMSG_INSTANCE_ID}")

if not ULTRAMSG_TOKEN or not ULTRAMSG_INSTANCE_ID:
    print("ERROR: Missing credentials!")
    exit(1)

ULTRAMSG_API_BASE = f"https://api.ultramsg.com/{ULTRAMSG_INSTANCE_ID}"

# Test 1: Send text with GET params
print("\n" + "="*60)
print("TEST 1: Send text message with token as GET param")
print("="*60)

url = f"{ULTRAMSG_API_BASE}/messages/chat"
params = {"token": ULTRAMSG_TOKEN}
payload = {
    "to": "+919876543210",
    "body": "Hello from bot - this is a test message",
    "priority": "10"
}

print(f"URL: {url}")
print(f"Params: {params}")
print(f"Payload: {payload}")

try:
    response = requests.post(url, params=params, json=payload, timeout=30)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    print(f"Response Text: {response.text}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"JSON Response: {result}")
        print(f"Success field: {result.get('success')}")
        print(f"All fields: {list(result.keys())}")
except Exception as e:
    print(f"ERROR: {str(e)}")

# Test 2: Try without priority field
print("\n" + "="*60)
print("TEST 2: Send text without priority field")
print("="*60)

payload2 = {
    "to": "+919876543210",
    "body": "Test message 2"
}

print(f"Payload: {payload2}")

try:
    response = requests.post(url, params=params, json=payload2, timeout=30)
    print(f"\nStatus Code: {response.status_code}")
    result = response.json()
    print(f"JSON Response: {result}")
except Exception as e:
    print(f"ERROR: {str(e)}")

# Test 3: Try with token in URL instead of params
print("\n" + "="*60)
print("TEST 3: Send text with token in URL path")
print("="*60)

url_with_token = f"{ULTRAMSG_API_BASE}/messages/chat?token={ULTRAMSG_TOKEN}"
payload3 = {
    "to": "+919876543210",
    "body": "Test message 3"
}

print(f"URL: {url_with_token}")
print(f"Payload: {payload3}")

try:
    response = requests.post(url_with_token, json=payload3, timeout=30)
    print(f"\nStatus Code: {response.status_code}")
    result = response.json()
    print(f"JSON Response: {result}")
except Exception as e:
    print(f"ERROR: {str(e)}")

# Test 4: Check instance info
print("\n" + "="*60)
print("TEST 4: Get instance info")
print("="*60)

url_info = f"{ULTRAMSG_API_BASE}/instance/info"
print(f"URL: {url_info}")
print(f"Params: {params}")

try:
    response = requests.get(url_info, params=params, timeout=30)
    print(f"\nStatus Code: {response.status_code}")
    result = response.json()
    print(f"Response: {result}")
except Exception as e:
    print(f"ERROR: {str(e)}")
