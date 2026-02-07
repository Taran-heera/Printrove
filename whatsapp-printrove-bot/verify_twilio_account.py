#!/usr/bin/env python
"""
Complete Twilio Account Verification
Diagnoses exactly what's wrong with your account
"""
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

from twilio.rest import Client
from utils.config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN

print("\n" + "="*70)
print("TWILIO ACCOUNT VERIFICATION SCRIPT")
print("="*70)

try:
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    
    print(f"\n[1] Getting Account Info...")
    account = client.api.account.fetch()
    
    print(f"    Account SID: {account.sid}")
    print(f"    Account Type: {account.type}")
    print(f"    Account Status: {account.status}")
    print(f"    Account Friendly Name: {account.friendly_name}")
    print(f"    Date Created: {account.date_created}")
    
    print(f"\n[2] Checking Phone Numbers...")
    phone_numbers = client.incoming_phone_numbers.stream(limit=5)
    count = 0
    for pn in phone_numbers:
        print(f"    - {pn.phone_number} ({pn.friendly_name})")
        count += 1
    if count == 0:
        print(f"    (No phone numbers found)")
    
    print(f"\n[3] Checking WhatsApp Support...")
    try:
        # Try to list WhatsApp services
        services = client.messaging.services.stream(limit=5)
        wha_count = 0
        for svc in services:
            print(f"    Service: {svc.friendly_name} ({svc.sid})")
            wha_count += 1
        if wha_count == 0:
            print(f"    (No messaging services found)")
    except:
        print(f"    (Cannot access messaging services)")
    
    print(f"\n[4] Account Summary:")
    print(f"    Credentials: VALID ✓")
    print(f"    Authentication: WORKING ✓")
    print(f"    Account Status: {account.status}")
    
    if account.status != "active":
        print(f"\n    ⚠️  WARNING: Account is {account.status}")
        print(f"    WhatsApp will NOT work until account is ACTIVE")
    else:
        print(f"\n    ✓ Account is active")
        print(f"\n[5] WhatsApp Setup Status:")
        print(f"    To send WhatsApp messages, you need:")
        print(f"    1. Active Twilio account ✓ (You have this)")
        print(f"    2. WhatsApp Business Account")
        print(f"    3. Trial or Production account")
        print(f"\n    Current Setup Limitations:")
        print(f"    - Trial accounts can only send to VERIFIED numbers")
        print(f"    - Production accounts can send to any WhatsApp number")
        print(f"    - Your phone must be verified in Twilio")
    
    print(f"\n" + "="*70)
    print("NEXT STEPS:")
    print("="*70)
    print(f"\n1. Go to: https://www.twilio.com/console")
    print(f"2. Check account status: {account.status.upper()}")
    print(f"3. Under 'Messaging' → 'Channels' → 'WhatsApp'")
    print(f"4. Verify WhatsApp Sandbox is ACTIVE")
    print(f"5. Check that your phone is VERIFIED")
    print(f"\n6. IF STILL NOT WORKING:")
    print(f"   Option A: Upgrade account to Production")
    print(f"   Option B: Contact Twilio support")
    print(f"   Option C: Create new account with full setup")
    print(f"\n" + "="*70 + "\n")
    
except Exception as e:
    print(f"\n[ERROR] Cannot connect to Twilio:")
    print(f"  {str(e)}")
    print(f"\n  Your credentials might be wrong!")
    print(f"  Go to: https://www.twilio.com/console")
    print(f"  Copy Account SID and Auth Token again")
    print(f"  Update .env file")
    print(f"  Restart server")
