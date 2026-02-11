# 🎯 Complete Setup Guide to Get Images Working

## Problem
You're not receiving images. This checklist will fix it.

---

## Step 1: Verify Server and ngrok are Running ✅

### Check Server Status
```bash
# Should return HTTP 200
curl http://127.0.0.1:9000/health
```

### Check ngrok Status
Go to: **http://127.0.0.1:4040** (ngrok dashboard)

You should see:
- **Session Status**: online
- **Forwarding**: https://xxxx.ngrok-free.dev -> http://127.0.0.1:9000
- **Copy your ngrok URL** from here (example: `https://abc123.ngrok-free.dev`)

---

## Step 2: Configure WebHook in UltraMsg ⭐ **CRITICAL**

This is the MOST IMPORTANT step. If this isn't configured, the bot won't receive messages.

**Go to:** https://ultramsg.com/dashboard

1. **Select your instance**: `instance161655`
2. Click **Settings** (gear icon)
3. Go to **Webhooks** tab
4. **Set Webhook URL** to:
   ```
   https://your-ngrok-url/webhook/whatsapp
   ```
   Example: `https://abc123.ngrok-free.dev/webhook/whatsapp`

5. **Select Events**:
   - ☑️ `message` (REQUIRED)
   - ☑️ `status` (optional)

6. Click **Save**
7. You should see: **Webhook Saved Successfully** ✓

### Test Webhook Connection
In UltraMsg dashboard, there should be a **Test** button next to the webhook URL.
- Click it
- Should return HTTP 200

---

## Step 3: Connect Your WhatsApp Account ⭐

**Go to:** https://ultramsg.com/dashboard

1. Select Instance: `instance161655`
2. Look for **QR Code** or **Link Account**
3. Open WhatsApp on your phone
4. Scan the QR code or click the link
5. When you see "Linked successfully" - you're done! ✓

---

## Step 4: Test the Bot

### Send Test Message from WhatsApp:
1. Open WhatsApp on your phone
2. **Important**: Message the EXACT number that's linked to your UltraMsg instance
3. Send any message: `"hello test"`

### Bot Should Respond:
- Within 2-3 seconds, bot sends: **"Generating your t-shirt design..."**

### Send Design Prompt:
```
a cool cat wearing sunglasses
```

### Bot Will:
1. Generate AI design (takes 10-15 seconds)
2. Send back preview image
3. Ask for order details
4. Design appears in gallery at `/gallery`

---

## Step 5: View Gallery

Once designs are created:

**Go to:** http://127.0.0.1:9000/gallery

You should see:
- Generated t-shirt designs
- Original prompts
- Timestamps
- Click to zoom

---

## ⚠️ Common Issues & Solutions

### Issue: "Bot not responding to messages"
**Cause:** Webhook not configured  
**Fix:** Follow Step 2 above

### Issue: "Webhook failing with 404"
**Cause:** ngrok URL changed  
**Fix:** 
- Get new ngrok URL from http://127.0.0.1:4040
- Update webhook URL in UltraMsg dashboard

### Issue: "Message sent but no design"
**Cause:** OpenAI API key invalid  
**Fix:** Check .env file for valid OPENAI_API_KEY

### Issue: "Gallery shows empty"
**Cause:** 
- No messages received (webhook issue)
- OR designs not being logged
**Fix:** 
- Verify webhook is working
- Check server logs for errors

### Issue: "Image generation too slow"
**Cause:** DALL-E API is slow
**Fix:** This is normal (10-20 seconds)

---

## 🔍 Debugging - How to Check What's Happening

### Check if Messages Are Being Received:
```powershell
# Look in the bot terminal for:
# [MESSAGE] From: +91XXXXXXXXXX | State: ...
```

### Check if Designs Are Logged:
```bash
cd "c:\Users\admin\Desktop\ant\ant\whatsapp-printrove-bot"
cat designs_log.json
```

If file doesn't exist = no messages received = webhook not working

### Check API Documentation:
Go to: **http://127.0.0.1:9000/docs**

You can test endpoints here:
- **POST** `/webhook/whatsapp` - Test webhook
- **GET** `/gallery/api` - View all designs

---

## ✅ Verification Checklist

Before and after each step, verify:

- [ ] Server running: http://127.0.0.1:9000/health (HTTP 200)
- [ ] ngrok tunnel active: http://127.0.0.1:4040 (Session Status: online)
- [ ] Webhook URL in UltraMsg dashboard is set
- [ ] Webhook returns HTTP 200 when tested
- [ ] WhatsApp account linked to UltraMsg instance
- [ ] Bot number is correct (check UltraMsg instance settings)
- [ ] Sent test message from WhatsApp
- [ ] Bot responded with "Generating design..."
- [ ] Sent design prompt
- [ ] Check gallery at `/gallery`

---

## 🚀 Next Steps

1. **Update ngrok URL in UltraMsg** (this is usually the issue)
2. **Send test message** from WhatsApp
3. **Wait 2-3 seconds** for bot response
4. **Check gallery** at http://127.0.0.1:9000/gallery

If you follow these steps, images will appear! 📸
