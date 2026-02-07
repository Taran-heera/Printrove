# Quick Start Guide - WhatsApp Printrove Bot

## 🚀 Get Running in 5 Minutes

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Edit `.env` and add your keys:

```env
OPENAI_API_KEY=sk-your-key-here
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
```

### 3. Initialize Database

```bash
python -c "from db.store import init_db; init_db()"
```

### 4. Start the Server

```bash
python run_server.py
```

You should see:
```
╔════════════════════════════════════════════════════════════╗
║   WhatsApp Printrove Bot - Twilio Sandbox Server          ║
╚════════════════════════════════════════════════════════════╝
📱 Twilio Sandbox Number: 8838228729
💬 WhatsApp Bot Number: +14155238886
🌐 Server Port: 9000
🔗 Starting ngrok tunnel...
```

### 5. Test the Bot

Send to `+14155238886` on WhatsApp:
```
join 8838228729
```

Then try:
```
A cool red t-shirt with a dragon design
```

## 📋 Sandbox Testing Setup

### For Twilio Sandbox (Free Testing)

**Sandbox Number:** `8838228729`

**Steps:**
1. Open WhatsApp on your phone
2. Message `+14155238886` (Bot's number)
3. Send: `join 8838228729`
4. Confirm when you see the join message
5. Start chatting!

### Expected Flow

```
User: A blue t-shirt with mountains
Bot: 🎨 Generating design...
Bot: [Sends generated image]
Bot: Order placed! #12345
```

## 🔧 Troubleshooting

**Port already in use?**
```bash
# Windows: Kill process on port 9000
netstat -ano | findstr :9000
taskkill /PID <PID> /F

# macOS/Linux: Kill process on port 9000
lsof -i :9000
kill -9 <PID>
```

**No ngrok tunnel?**
- Server still works locally at http://127.0.0.1:9000
- For webhooks, get ngrok from: https://ngrok.com/download
- Place ngrok.exe in parent directory and re-run

**Database error?**
```bash
rm db.sqlite3
python -c "from db.store import init_db; init_db()"
```

## 📞 Need Help?

See `ARCHITECTURE.md` for complete documentation.

---

**Status:** ✅ Ready to Deploy
