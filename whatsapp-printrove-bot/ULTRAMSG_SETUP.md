# UltraMsg Quick Start Guide

## ✓ Setup Complete!

Your WhatsApp bot has been successfully migrated from Twilio to UltraMsg. Here's what you need to do right now:

---

## 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

## 2. Verify Your UltraMsg Configuration

```bash
python verify_ultramsg_account.py
```

This will check:
- ✓ Environment variables are set
- ✓ UltraMsg API is reachable
- ✓ Instance is configured correctly

---

## 3. Configure Webhook in UltraMsg Dashboard

**Go to:** https://ultramsg.com/dashboard

1. Select Instance: `instance161655`
2. Click **Settings** → **Webhooks**
3. Set URL to: `{YOUR_PUBLIC_URL}/webhook/whatsapp`
   - Example: `https://abc123.ngrok-free.dev/webhook/whatsapp`
4. Save and Test

**For Local Testing:**
```bash
# In a separate terminal, start ngrok:
./ngrok.exe http 9000

# Use the HTTPS URL from ngrok in UltraMsg dashboard
```

---

## 4. Start the Server

**Option A - Development Mode (with auto-reload):**
```bash
python run_server.py
```

**Option B - Quick Start:**
```bash
python quick_start_server.py
```

Server will run on: `http://localhost:9000`

---

## 5. Test the Bot!

### Via WhatsApp:
1. Open WhatsApp on your phone
2. Message the number linked to your UltraMsg instance
3. Send a test prompt: **"a cat wearing sunglasses"**

### Wait for:
1. ✓ "Generating your t-shirt design..." message
2. ✓ Design preview image
3. ✓ Request for order details

### Send Order Details:
```
NAME: Your Name
PHONE: +919876543210
EMAIL: your@email.com
ADDRESS1: 123 Main Street
CITY: Mumbai
STATE: Maharashtra
PINCODE: 400001
SIZE: M
COLOR: Black
QTY: 1
```

---

## UltraMsg Credentials (Already Configured)

```
Token: d9s1xb850o8ieaqt
Instance ID: instance161655
API Base: https://api.ultramsg.com/instance161655
```

These are already set in your `.env` file.

---

## What Was Changed?

✓ **Twilio removed** - All Twilio imports and client code removed  
✓ **UltraMsg added** - New API integration using requests library  
✓ **Webhooks updated** - Now handles UltraMsg JSON format  
✓ **Config updated** - New environment variables  
✓ **Dependencies updated** - Removed twilio, kept requests  

**All features intact:**
- T-shirt design generation
- Image sending
- Order processing
- Error handling
- Session management

---

## Key Files Changed

| File | What Changed |
|------|--------------|
| `.env` | Added ULTRAMSG_TOKEN, ULTRAMSG_INSTANCE_ID |
| `services/whatsapp_service.py` | Complete rewrite for UltraMsg API |
| `routes/whatsapp_webhook.py` | Updated webhook handler |
| `utils/config.py` | Updated config vars |
| `requirements.txt` | Removed twilio |

---

## Troubleshooting

### Message says "Cannot connect to UltraMsg TLS certificate error"
- This may happen on first try, just retry
- UltraMsg API is working

### Not receiving messages
- Check webhook URL in UltraMsg dashboard
- Make sure URL is publicly accessible
- Verify in UltraMsg logs/messages section

### Wrong phone number format
- Always use: `+country_code_phone`
- Example: `+91` for India

---

## Useful Commands

```bash
# Run server
python run_server.py

# Verify setup
python verify_ultramsg_account.py

# Check logs
tail -f bot.log

# Test API docs
# Go to: http://localhost:9000/docs
```

---

## Next: Production Deployment

When ready to go live:
1. Update `PUBLIC_BASE_URL` in `.env` to your production URL
2. Set up webhook with production URL in UltraMsg dashboard
3. Update `PORT` if needed
4. Run with production server (uvicorn with workers)

---

## Support

- UltraMsg Dashboard: https://ultramsg.com/dashboard
- Full Migration Docs: See `ULTRAMSG_MIGRATION.md`
- Original Code Backup: See commented sections in files

---

**Everything is ready! Start the server and send your first test message now! 🚀**
