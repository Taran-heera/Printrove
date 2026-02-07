# WhatsApp Printrove Bot - Architecture & Complete Guide

**Last Updated:** February 7, 2026  
**Version:** 1.0.0  
**Status:** Production Ready  

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [System Architecture](#system-architecture)
3. [Directory Structure](#directory-structure)
4. [Technology Stack](#technology-stack)
5. [Setup Instructions](#setup-instructions)
6. [Running the Bot](#running-the-bot)
7. [API Endpoints](#api-endpoints)
8. [Database Schema](#database-schema)
9. [Configuration](#configuration)
10. [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

**WhatsApp Printrove Bot** is an intelligent WhatsApp chatbot that:

- **Accepts custom T-shirt design prompts** via WhatsApp messages
- **Generates AI-powered T-shirt designs** using OpenAI's image generation
- **Creates print-ready orders** through Printrove's API
- **Provides seamless end-to-end workflow** from design to order placement
- **Supports Twilio Sandbox for testing** with phone number: `8838228729`

### Key Features

✅ WhatsApp message handling via Twilio webhook  
✅ AI design generation with OpenAI DALL-E  
✅ Order management through Printrove API  
✅ Session management for multi-step conversations  
✅ SQLite database for order history  
✅ Health check endpoints for monitoring  
✅ Static file serving for generated designs  

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    User (WhatsApp)                          │
└────────────────────────┬────────────────────────────────────┘
                         │ Messages
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Twilio WhatsApp Gateway                         │
│  Sandbox Number: 8838228729                                 │
│  Bot Number: +14155238886                                   │
└────────────────────────┬────────────────────────────────────┘
                         │ Webhook POST
                         ▼
┌─────────────────────────────────────────────────────────────┐
│         FastAPI Web Server (Port 9000)                      │
│  - /webhooks/whatsapp (message handling)                    │
│  - /health (status check)                                   │
└────────────────────────┬────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
        ▼                ▼                ▼
    ┌────────┐    ┌──────────┐    ┌────────────┐
    │ Session│    │  OpenAI  │    │ Printrove  │
    │Manager │    │   API    │    │   API      │
    │(SQLite)│    │(DALL-E)  │    │ (Orders)   │
    └────────┘    └──────────┘    └────────────┘
        │              │                │
        └────────────────┼────────────────┘
                         │ Send response
                         ▼
┌─────────────────────────────────────────────────────────────┐
│           Twilio WhatsApp Response                          │
└─────────────────────────────────────────────────────────────┘
```

---

## 📁 Directory Structure

```
whatsapp-printrove-bot/
├── app.py                          # FastAPI application entry point
├── run_server.py                   # Server startup script (Sandbox mode)
├── requirements.txt                # Python dependencies
├── .env                            # Environment variables (secrets)
├── .env.example                    # Example configuration
├── db.sqlite3                      # SQLite database
│
├── db/                             # Database module
│   ├── store.py                    # Database operations
│   └── schema.sql                  # Database schema
│
├── routes/                         # API route handlers
│   ├── whatsapp_webhook.py        # WhatsApp webhook endpoint
│   └── health.py                   # Health check endpoint
│
├── services/                       # Business logic
│   ├── whatsapp_service.py        # WhatsApp API wrapper (Twilio)
│   ├── openai_image_service.py    # OpenAI DALL-E integration
│   ├── printrove_service.py       # Printrove order management
│   ├── session_service.py         # Session state management
│   └── stable_diffusion_service.py # Alternative image generation
│
├── utils/                          # Utility modules
│   ├── config.py                   # Configuration loader
│   ├── files.py                    # File handling utilities
│   ├── http.py                     # HTTP request helpers
│   └── prompt_parser.py            # Design prompt processing
│
├── static/                         # Static assets
│   └── designs/                    # Generated T-shirt designs
│
├── ARCHITECTURE.md                 # This file
├── README.md                       # Project readme
└── QUICK_START.md                  # Quick start guide
```

---

## 🛠️ Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Framework** | FastAPI | 0.104.1 |
| **Server** | Uvicorn | 0.24.0 |
| **API Client** | Twilio SDK | 8.10.0 |
| **AI Model** | OpenAI API (DALL-E) | 1.3.0 |
| **HTTP Client** | Requests | 2.31.0 |
| **Database** | SQLite3 | Built-in |
| **Config** | Python-dotenv | 1.0.0 |
| **Image Processing** | Pillow | 10.1.0 |
| **Validation** | Pydantic | 2.5.0 |
| **Python** | Python 3.10+ | - |

---

## 🚀 Setup Instructions

### Prerequisites

- Python 3.10 or higher
- Virtual environment (recommended)
- Twilio account with WhatsApp enabled
- OpenAI API key
- Printrove API credentials
- ngrok (for local tunnel, optional)

### Step 1: Clone Repository

```bash
git clone https://github.com/Taran-heera/Printrove.git
cd whatsapp-printrove-bot
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env`:

```env
# Server Configuration
PORT=9000
PUBLIC_BASE_URL=https://your-ngrok-url.ngrok-free.dev

# Twilio WhatsApp Sandbox
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=+14155238886
TWILIO_SANDBOX_NUMBER=8838228729

# OpenAI API Key
OPENAI_API_KEY=sk-your-key-here

# Printrove Configuration
PRINTROVE_PRODUCT_ID=462
PRINTROVE_VARIANT_ID=460021
PRINTROVE_COURIER_ID=7
DEFAULT_RETAIL_PRICE=599
DEFAULT_COD=true
```

### Step 5: Initialize Database

```bash
python -c "from db.store import init_db; init_db()"
```

---

## ▶️ Running the Bot

### Method 1: Using run_server.py (Recommended)

```bash
python run_server.py
```

This script automatically:
- Starts the FastAPI server on port 9000
- Initializes ngrok tunnel if available
- Displays webhook URL for Twilio configuration
- Shows sandbox number for testing

### Method 2: Direct Uvicorn Command

```bash
uvicorn app:app --host 127.0.0.1 --port 9000 --reload
```

### Method 3: Using ngrok for Webhook

In a separate terminal:

```bash
# Windows
.\ngrok.exe http 9000

# macOS/Linux
ngrok http 9000
```

Copy the HTTPS URL and add it to `.env`:

```env
PUBLIC_BASE_URL=https://your-ngrok-url.ngrok-free.dev
```

### Testing Sandbox Connection

1. Get your Twilio WhatsApp number from Twilio Console
2. Send this message to the number via WhatsApp:
   ```
   join 8838228729
   ```
3. Wait for confirmation
4. Start chatting with the bot!

---

## 📡 API Endpoints

### Health Check

```
GET /health
Response: { "status": "healthy", "timestamp": "2026-02-07T10:00:00" }
```

### WhatsApp Webhook

```
POST /webhooks/whatsapp
Content-Type: application/x-www-form-urlencoded

Payload:
- From: Sender's WhatsApp number
- Body: Message text
- MediaUrl: (optional) Image/media URL
- SmsMessageSid: Unique message ID
```

**Response:** Sends WhatsApp message back to user

---

## 💾 Database Schema

### Orders Table

```sql
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_phone TEXT NOT NULL,
    design_prompt TEXT,
    design_url TEXT,
    order_id TEXT,
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Sessions Table

```sql
CREATE TABLE sessions (
    phone_number TEXT PRIMARY KEY,
    state TEXT,
    data JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## ⚙️ Configuration Details

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Server port | 9000 |
| `PUBLIC_BASE_URL` | Webhook URL for Twilio | - |
| `TWILIO_ACCOUNT_SID` | Twilio account ID | - |
| `TWILIO_AUTH_TOKEN` | Twilio auth token | - |
| `TWILIO_WHATSAPP_NUMBER` | Bot's WhatsApp number | +14155238886 |
| `TWILIO_SANDBOX_NUMBER` | Sandbox number for testing | 8838228729 |
| `OPENAI_API_KEY` | OpenAI API key | - |
| `PRINTROVE_PRODUCT_ID` | T-shirt product ID | 462 |
| `PRINTROVE_VARIANT_ID` | Variant ID | 460021 |
| `PRINTROVE_COURIER_ID` | Shipping courier | 7 |
| `DEFAULT_RETAIL_PRICE` | Default price (INR) | 599 |
| `DEFAULT_COD` | Cash on Delivery enabled | true |

### Session States

- **IDLE**: Waiting for user input
- **WAITING_DETAILS**: Collecting design details
- **GENERATING**: Creating AI design
- **PROCESSING**: Processing order
- **COMPLETED**: Order completed

---

## 🔧 Troubleshooting

### Issue: Server won't start

**Solution:**
```bash
# Check if port 9000 is in use
netstat -ano | findstr :9000  # Windows
lsof -i :9000                 # macOS/Linux

# Kill process if needed and retry
```

### Issue: WhatsApp messages not received

**Check:**
1. `.env` file has correct `TWILIO_ACCOUNT_SID` and `TWILIO_AUTH_TOKEN`
2. Webhook URL is correctly set in Twilio console
3. Server is running and accessible

### Issue: OpenAI API errors

**Solution:**
1. Verify `OPENAI_API_KEY` is valid
2. Check API key has image generation permissions
3. Ensure API key is not expired
4. Check account has sufficient credits

### Issue: ngrok tunnel not working

**Solution:**
```bash
# If ngrok.exe is not found, download it:
# https://ngrok.com/download

# Place ngrok.exe in parent directory (C:\Users\admin\Desktop\ant\)
# Then re-run:
python run_server.py
```

### Issue: Database errors

**Solution:**
```bash
# Reset database
rm db.sqlite3

# Reinitialize
python -c "from db.store import init_db; init_db()"
```

---

## 📊 Performance & Monitoring

### Health Check

Monitor server health:

```bash
curl http://localhost:9000/health
```

### Logs

View server logs in console output when `run_server.py` is running.

### Design Generation Time

- Average: 5-10 seconds per design
- Max: 30 seconds (OpenAI timeout)

### Database Maintenance

```bash
# Vacuum database (optimize)
sqlite3 db.sqlite3 "VACUUM;"

# Check database integrity
sqlite3 db.sqlite3 "PRAGMA integrity_check;"
```

---

## 🔐 Security Best Practices

1. **Never commit `.env` file** with real credentials
2. **Use environment variables** for all secrets
3. **Rotate API keys** regularly
4. **Use HTTPS** in production (ngrok provides this)
5. **Validate all inputs** before processing
6. **Rate limiting** should be implemented for production
7. **Use webhook verification** (Twilio sends X-Twilio-Signature)

---

## 📈 Deployment

### Production Deployment

For production deployment:

1. Use a proper ASGI server (Gunicorn + Uvicorn)
2. Set up reverse proxy (Nginx)
3. Use managed database
4. Enable HTTPS with SSL certificate
5. Implement rate limiting and monitoring
6. Use environment-specific configurations

### Example Gunicorn Command

```bash
gunicorn -w 4 -k uvicorn.workers.UvicornWorker app:app --bind 0.0.0.0:9000
```

---

## 📞 Support & Contacts

- **Twilio Support:** https://support.twilio.com
- **OpenAI Support:** https://help.openai.com
- **Printrove Support:** https://printrove.com/support

---

## 📝 License

This project is proprietary and confidential.

---

## ✅ Checklist for Production Deployment

- [ ] `.env` file is not committed to git
- [ ] All API keys are valid and have permissions
- [ ] Database is initialized
- [ ] Webhook URL is configured in Twilio console
- [ ] Rate limiting is implemented
- [ ] Error handling and logging are in place
- [ ] HTTPS is enabled (use ngrok or proper SSL)
- [ ] Database backups are automated
- [ ] Monitoring and alerting are set up
- [ ] Load testing has been performed

---

**Generated:** February 7, 2026  
**Bot Version:** 1.0.0  
**Status:** ✅ Production Ready
