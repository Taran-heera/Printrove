# 🎨 WhatsApp Printrove Bot - T-Shirt Design AI Generator

A FastAPI-based WhatsApp bot that generates custom t-shirt designs using OpenAI's DALL-E and integrates with Printrove for order management.

## ✨ Features

- **AI-Powered Design Generation**: Uses OpenAI DALL-E 3 to create unique t-shirt designs
- **WhatsApp Integration**: Send design prompts via WhatsApp
- **Order Management**: Collect and process customer orders
- **Image Preview**: Send design previews before confirming orders
- **Session Management**: SQLite-based session persistence
- **Public URL Tunneling**: ngrok for exposing local server to WhatsApp

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.8+
- Windows PowerShell
- ngrok account (free tier: https://ngrok.com)

### 2. Configuration

Edit `.env` file with your credentials:

```env
# Server
PORT=9000
PUBLIC_BASE_URL=https://your-ngrok-url.ngrok-free.dev

# Twilio WhatsApp (get from https://www.twilio.com/console)
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=+14155238886

# OpenAI API (get from https://platform.openai.com/api-keys)
OPENAI_API_KEY=sk-proj-your-key

# Printrove Configuration
PRINTROVE_PRODUCT_ID=462
PRINTROVE_VARIANT_ID=460021
PRINTROVE_COURIER_ID=7
DEFAULT_RETAIL_PRICE=599
DEFAULT_COD=true
```

### 3. Install Dependencies

```powershell
cd C:\Users\admin\Desktop\ant\ant\whatsapp-printrove-bot
pip install -r requirements.txt
```

### 4. Start the Server

**Option A: Using startup script (Recommended)**

```powershell
.\START_SERVER.ps1
```

**Option B: Manual startup**

Terminal 1 - Start ngrok:
```powershell
cd C:\Users\admin\Desktop\ant\ant
.\ngrok.exe http 8000
```

Terminal 2 - Start FastAPI server:
```powershell
cd C:\Users\admin\Desktop\ant\ant\whatsapp-printrove-bot
python run_server.py
```

### 5. Configure Twilio Webhook

In Twilio Console:
1. Go to WhatsApp Settings → Sandbox Settings
2. Set the webhook URL to: `https://your-ngrok-url.ngrok-free.dev/webhook/whatsapp`
3. Save

## 📞 How to Use

1. **Start the server** (see above)
2. **Send a WhatsApp message** to your Twilio WhatsApp number with a design prompt:
   - Example: "Make a t-shirt with a rainbow lion"
3. **Receive design preview** - Bot generates and sends design image
4. **Provide order details** - Send customer information:
   ```
   NAME: John Doe
   PHONE: 9876543210
   EMAIL: john@example.com
   ADDRESS1: 123 Main Street
   CITY: New York
   STATE: NY
   PINCODE: 10001
   SIZE: L
   COLOR: Black
   QTY: 2
   ```
5. **Order created** - Bot confirms order with ID and details

## 📂 Project Structure

```
whatsapp-printrove-bot/
├── app.py                 # FastAPI main application
├── run_server.py          # Server launcher
├── START_SERVER.ps1       # Automated startup script
├── requirements.txt       # Python dependencies
├── .env                   # Configuration (keep secret!)
├── db/
│   ├── store.py          # SQLite database operations
│   └── schema.sql        # Database schema
├── routes/
│   ├── health.py         # Health check endpoint
│   └── whatsapp_webhook.py  # WhatsApp message handler
├── services/
│   ├── openai_image_service.py   # DALL-E integration
│   ├── whatsapp_service.py       # Twilio integration
│   ├── session_service.py        # Session management
│   └── printrove_service.py      # Printrove API
├── utils/
│   ├── config.py         # Configuration loader
│   ├── files.py          # File operations
│   ├── http.py           # HTTP utilities
│   └── prompt_parser.py  # Prompt normalization
└── static/
    └── designs/          # Generated design images
```

## 🔧 API Endpoints

- `GET /health` - Server health check
- `GET /webhook/whatsapp` - Webhook verification
- `POST /webhook/whatsapp` - Receive WhatsApp messages
- `GET /docs` - Swagger UI documentation

## 🐛 Troubleshooting

**Server won't start**
- Check if port 8000 is in use: `netstat -ano | findstr :8000`
- Kill process: `Get-Process -Name python | Stop-Process -Force`

**No responses from bot**
- Verify ngrok is running (check http://127.0.0.1:4040)
- Check Twilio webhook URL in console
- Verify all .env variables are set correctly

**Design generation fails**
- Check OpenAI API key is valid
- Ensure account has sufficient credits
- Check error logs in terminal

**WhatsApp message not received**
- Verify Twilio credentials
- Check webhook URL in Twilio console
- Verify ngrok tunnel is active

## 📝 Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| PORT | Yes | Server port (default: 9000) |
| PUBLIC_BASE_URL | Yes | ngrok public URL |
| TWILIO_ACCOUNT_SID | Yes | Twilio account ID |
| TWILIO_AUTH_TOKEN | Yes | Twilio auth token |
| TWILIO_WHATSAPP_NUMBER | Yes | Twilio WhatsApp number |
| OPENAI_API_KEY | Yes | OpenAI API key |
| PRINTROVE_PRODUCT_ID | Yes | Product ID for Printrove |
| PRINTROVE_VARIANT_ID | Yes | Variant ID for Printrove |
| PRINTROVE_COURIER_ID | Yes | Courier ID for Printrove |
| DEFAULT_RETAIL_PRICE | No | Default price (599) |
| DEFAULT_COD | No | Cash on delivery (true) |

## 📚 Technologies

- **FastAPI** - Web framework
- **Uvicorn** - ASGI server
- **Twilio** - WhatsApp integration
- **OpenAI** - DALL-E image generation
- **SQLite** - Database
- **ngrok** - Public URL tunneling

## 🔒 Security Notes

- Never commit `.env` file to git
- Keep OpenAI API key secret
- Use Twilio auth token safely
- Keep ngrok URL private

## 📞 Support

For issues or questions:
1. Check troubleshooting section above
2. Review logs in server terminal
3. Verify all credentials in .env file
4. Check ngrok dashboard at http://127.0.0.1:4040
