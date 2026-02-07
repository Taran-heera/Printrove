# ✅ TWILIO SANDBOX SETUP - GET YOUR BOT RESPONDING

Your server is now **RUNNING** on port 8000. Here's what you need to do to make the bot respond to your messages.

---

## 🔧 SETUP YOUR TWILIO SANDBOX (5 Minutes)

### Your Twilio Credentials (Verified ✅)
```
Account SID: AC81a6e1c3437701e3f3f2a6fd608fb02
Auth Token: e8be9f5e0c5e10180e68d182a0ac7dfe ✅
Your Number: +13145573837
Bot WhatsApp: +14155238886
Webhook URL: https://uncommendably-unconformed-susann.ngrok-free.dev/webhook/whatsapp
```

---

## 📱 STEP 1: ADD YOUR PHONE NUMBER TO SANDBOX

1. Go to: **https://www.twilio.com/console/sms/whatsapp/sandbox**
2. Look for **"Sandbox Participants"** section
3. Enter your phone number: **+918838228729**
4. Click **"Add"**
5. You'll get a WhatsApp message from Twilio confirming

---

## ✅ STEP 2: VERIFY WEBHOOK IS CONFIGURED

1. In Twilio Console, go to **WhatsApp Sandbox Settings**
2. Look for **"When a message comes in"**
3. **URL should be**: 
   ```
   https://uncommendably-unconformed-susann.ngrok-free.dev/webhook/whatsapp
   ```
4. **Method**: POST
5. **Click Save** ✅

---

## 🚀 STEP 3: TEST WITH YOUR PHONE

Once your number is added to the sandbox:

1. **Open WhatsApp** on your phone
2. **Look for chat** from +1 415 523 8886 (Twilio Sandbox)
3. **Send**: `join broken-thousand` (if it's your first time)
4. **Then send**: `design a red t shirt`
5. **Wait 10-15 seconds**
6. **Bot should respond** with:
   - 🎨 "Generating your t-shirt design..."
   - [Image] T-shirt design preview
   - "Perfect! Now send your order details..."

---

## 📋 COMPLETE MESSAGE FLOW

```
YOU: "Design a red t shirt"
     ↓
BOT: "🎨 Generating your t-shirt design..."
     ↓ (10-15 seconds)
BOT: [Sends image] "Here's your design preview ✅"
     ↓
BOT: "Perfect! Now send your order details:
      NAME: Your Name
      PHONE: Your Phone
      EMAIL: Your Email
      ADDRESS1: Street Address
      CITY: City
      STATE: State
      PINCODE: Pin Code
      SIZE: S/M/L/XL
      COLOR: Color Name
      QTY: Quantity"
     ↓
YOU: [Send order details]
     ↓
BOT: "✅ Order Created!
      Order ID: ORD_1707001234
      Design: design a red t shirt
      Qty: 1
      Name: [Your Name]
      Shipping: [City], [State]
      
      Thank you! 🎉"
```

---

## 🔍 VERIFY EVERYTHING IS WORKING

### Check Server is Running:
```
Open browser: http://127.0.0.1:8000/health
Should show: {"ok":true}
```

### Check ngrok Tunnel:
```
Terminal output should show:
url=https://uncommendably-unconformed-susann.ngrok-free.dev
```

### Check Twilio Webhook:
```
Go to: https://www.twilio.com/console/sms/whatsapp/sandbox
Look for: "When a message comes in"
Should show: https://uncommendably-unconformed-susann.ngrok-free.dev/webhook/whatsapp
```

---

## ⚠️ IMPORTANT: TRIAL ACCOUNT LIMITATIONS

Your Twilio account is in **TRIAL MODE**:
- ✅ Can send/receive from **verified numbers only**
- ✅ Your number (+918838228729) is verified
- ❌ Cannot send to unverified numbers
- 💡 Upgrade account to lift restrictions (add payment method)

---

## 🎯 QUICK CHECKLIST

- [ ] Go to Twilio Console: https://www.twilio.com/console/sms/whatsapp/sandbox
- [ ] Add your number: +918838228729 to Sandbox Participants
- [ ] Verify webhook URL is set to: https://uncommendably-unconformed-susann.ngrok-free.dev/webhook/whatsapp
- [ ] Open WhatsApp on your phone
- [ ] Message +1 415 523 8886
- [ ] Send: "join broken-thousand"
- [ ] Send: "design a red t shirt"
- [ ] Wait 10-15 seconds for response
- [ ] Bot should send you a design image!

---

## 💡 TIPS

### Best Design Prompts:
✅ "Design a red t shirt"
✅ "Create a modern gaming t-shirt"
✅ "Make a vintage retro design"
✅ "Design a minimalist logo tee"

### If Bot Doesn't Respond:
1. Check WhatsApp message was actually sent
2. Wait full 10-15 seconds (design generation takes time)
3. Check phone number is in Twilio sandbox
4. Verify webhook URL in Twilio console
5. Restart server if needed

### Order Details Format:
Make sure to use EXACTLY this format:
```
NAME: Your Name
PHONE: Your Number
EMAIL: Your Email
ADDRESS1: Street
CITY: City
STATE: State
PINCODE: Code
SIZE: L
COLOR: Black
QTY: 1
```

---

## 🚀 STATUS

- ✅ Server: Running on port 8000
- ✅ ngrok tunnel: Active and forwarding
- ✅ Twilio auth: Valid credentials configured
- ✅ OpenAI API: Ready for design generation
- ⏳ Pending: Your number added to sandbox + webhook URL verified

**Once you complete the setup above, your bot will start responding!** 🎉
