# Quick Start Guide

## 🚀 Get Started in 2 Minutes

### Step 1: Start the Backend Server

```bash
cd .venv/backends
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

### Step 2: Open the Frontend

Open the frontend HTML file in your browser:
```
.venv/frontends/index.html
```

Or serve it with a simple HTTP server:
```bash
# Python 3
python -m http.server 8000 --directory .venv/frontends
```

Then visit: `http://localhost:8000`

### Step 3: Use the Application

1. **Select Language**: Choose from English, Tamil, Hindi, Malayalam, or Telugu
2. **Upload Audio**: Select an MP3, WAV, or other audio file
3. **Click "Analyze Voice"**: Submit for processing
4. **View Results**: Get classification and confidence score

---

## 📋 Files Overview

### Backend (`/.venv/backends/`)

| File | Purpose |
|------|---------|
| `app.py` | Main Flask API server |
| `requirements.txt` | Python dependencies |

### Frontend (`/.venv/frontends/`)

| File | Purpose |
|------|---------|
| `index.html` | Complete web interface (HTML + CSS + JS) |

### Root Files

| File | Purpose |
|------|---------|
| `test_api.py` | Test suite for API validation |
| `example_usage.py` | Python script example |
| `README.md` | Full documentation |
| `QUICKSTART.md` | This file |

---

## 🧪 Test the API

### Option 1: Using Python Script

```bash
python example_usage.py your_audio_file.mp3 english
```

### Option 2: Using cURL

```bash
# Create base64 from audio file
AUDIO_B64=$(base64 -w 0 sample.mp3)

# Send request
curl -X POST http://127.0.0.1:5000/detect \
  -H "Content-Type: application/json" \
  -d '{"audio":"'$AUDIO_B64'","language":"english"}'
```

### Option 3: Using Test Suite

```bash
python test_api.py
```

---

## 🔧 Troubleshooting

### API won't start
- Check if port 5000 is already in use
- Try: `netstat -ano | findstr :5000`
- Kill process: `taskkill /PID <PID> /F`

### CORS/Browser issues
- Try opening frontend from `file://` protocol
- Or serve with HTTP server (see Step 2 above)

### Audio processing errors
- Check audio format (MP3, WAV supported)
- Ensure file size < 50MB
- Audio should be at least 0.5 seconds long

---

## 📊 API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/` | Server status |
| GET | `/health` | Health check |
| POST | `/detect` | Voice detection |

---

## 🌐 Supported Languages

- 🇺🇸 English
- 🇮🇳 Tamil
- 🇮🇳 Hindi
- 🇮🇳 Malayalam
- 🇮🇳 Telugu

---

## 💡 Example Response

```json
{
  "status": "success",
  "language": "English",
  "classification": "Human-Generated",
  "confidence_score": 0.8234,
  "explanation": "Audio exhibits natural human speech characteristics",
  "timestamp": "2026-02-03T10:30:00.000000"
}
```

---

## 📞 Support

1. **Check browser console** (F12) for frontend errors
2. **Check terminal** where backend is running for server errors
3. **Verify** audio file is valid and supported format
4. **Review** README.md for detailed documentation

---

**Happy Voice Detection! 🎙️**
