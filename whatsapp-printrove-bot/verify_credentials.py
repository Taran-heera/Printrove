#!/usr/bin/env python3
"""
Diagnostic information about UltraMsg credentials and configuration
"""
import os
from dotenv import load_dotenv

load_dotenv()

ULTRAMSG_TOKEN = os.getenv("ULTRAMSG_TOKEN")
ULTRAMSG_INSTANCE_ID = os.getenv("ULTRAMSG_INSTANCE_ID")

print("="*70)
print("ULTRAMSG CREDENTIAL VERIFICATION")
print("="*70)

print(f"\n✓ Token loaded: {bool(ULTRAMSG_TOKEN)}")
if ULTRAMSG_TOKEN:
    print(f"  - Full value: {ULTRAMSG_TOKEN}")
    print(f"  - Length: {len(ULTRAMSG_TOKEN)}")
    print(f"  - First 10 chars: {ULTRAMSG_TOKEN[:10]}")

print(f"\n✓ Instance ID loaded: {bool(ULTRAMSG_INSTANCE_ID)}")
if ULTRAMSG_INSTANCE_ID:
    print(f"  - Full value: {ULTRAMSG_INSTANCE_ID}")
    print(f"  - Length: {len(ULTRAMSG_INSTANCE_ID)}")

print(f"\n✓ API Base URL: https://api.ultramsg.com/{ULTRAMSG_INSTANCE_ID if ULTRAMSG_INSTANCE_ID else 'UNKNOWN'}")

print("\n" + "="*70)
print("TROUBLESHOOTING STEPS")
print("="*70)

print("""
API is returning: "Wrong token. Please provide token as a GET parameter."

This error occurs when:
1. Token value is incorrect or expired
2. Instance ID is incorrect  
3. Account credentials were changed/reset
4. Token was revoked

STEPS TO FIX:
1. Open UltraMsg dashboard: https://ultramsg.com/dashboard
2. Click on "Instances" or "API Keys" section
3. Verify the token value matches what's in your .env file:
   - Current token in .env: {token}
   - Expected in dashboard: [CHECK DASHBOARD]
4. Verify the instance ID matches:
   - Current instance in .env: {instance}
   - Expected in dashboard: [CHECK DASHBOARD]
5. If they don't match, update your .env file with correct values
6. Try the test again

ALTERNATIVE:
If you don't have valid UltraMsg credentials, you can:
1. Test with Mock Mode: Set MOCK_API=true in .env
2. Create new UltraMsg account at https://ultramsg.com
3. Use Twilio instead (credentials provided in original .env)
""".format(
    token=ULTRAMSG_TOKEN or "NOT SET",
    instance=ULTRAMSG_INSTANCE_ID or "NOT SET"
))

print("\n" + "="*70)
print(".env file location:")
print(".env expected at: c:\\Users\\admin\\Desktop\\ant\\ant\\whatsapp-printrove-bot\\.env")

# Check if .env file exists
import pathlib
env_path = pathlib.Path("c:\\Users\\admin\\Desktop\\ant\\ant\\whatsapp-printrove-bot\\.env")
if env_path.exists():
    print(f"✓ .env file EXISTS")
    print(f"  Size: {env_path.stat().st_size} bytes")
else:
    print(f"✗ .env file NOT FOUND")
    print("  Create it with: cat > .env << 'EOF'")
    print("  ULTRAMSG_TOKEN=your_token_here")
    print("  ULTRAMSG_INSTANCE_ID=your_instance_here")
    print("  EOF")

print("="*70)
