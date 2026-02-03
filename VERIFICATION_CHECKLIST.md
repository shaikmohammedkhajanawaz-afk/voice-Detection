# ✅ VERIFICATION CHECKLIST

This file helps you verify that your AI-Generated Voice Detection system is working correctly.

---

## 📋 Pre-Flight Checklist

### 1. Check File Structure
```
Ai-hackathon/
├── .venv/backends/
│   ├── app.py                    ✓ (281 lines, complete backend)
│   └── requirements.txt          ✓ (7 packages listed)
├── .venv/frontends/
│   └── index.html               ✓ (400+ lines, complete UI)
├── README.md                    ✓ (Full documentation)
├── QUICKSTART.md                ✓ (Quick start guide)
├── test_api.py                  ✓ (Test suite)
└── example_usage.py             ✓ (Usage example)
```

**Action**: Verify all files exist
```bash
ls -la .venv/backends/
ls -la .venv/frontends/
```

---

## 🔧 Installation Verification

### 2. Check Python Version
```bash
python --version
```
✓ Should be 3.8 or higher

### 3. Check Dependencies Installed
```bash
pip list | grep -E "flask|librosa|numpy|scipy"
```

✓ Should show:
- flask (3.x)
- flask-cors (4.x)
- librosa (0.x)
- numpy (1.x)
- soundfile (0.x)
- scipy (1.x)
- audioread (3.x)

### 4. Install Dependencies (if needed)
```bash
cd .venv/backends
pip install -r requirements.txt
```

---

## 🚀 Backend Verification

### 5. Start the Backend Server
```bash
cd .venv/backends
python app.py
```

✓ Expected output:
```
 * Serving Flask app 'app'
 * Debug mode: off
 * Running on http://127.0.0.1:5000
 * Running on http://192.168.x.x:5000
 * Press CTRL+C to quit
```

**Note**: Keep this terminal open!

### 6. Test Backend Health (New Terminal)
```bash
curl http://127.0.0.1:5000/health
```

✓ Expected response:
```json
{
  "status": "healthy",
  "service": "Voice Detection API",
  "timestamp": "..."
}
```

Or using Python:
```bash
python -c "import requests; print(requests.get('http://127.0.0.1:5000/health').json())"
```

### 7. Test Backend Endpoints

**Homepage**:
```bash
curl http://127.0.0.1:5000/
```

✓ Should return API status with supported languages

---

## 🎨 Frontend Verification

### 8. Open Frontend
Option A - Direct file:
```
Open .venv/frontends/index.html in your browser
```

Option B - HTTP Server:
```bash
python -m http.server 8000 --directory .venv/frontends
# Then visit: http://localhost:8000
```

### 9. Check Frontend Loads
✓ You should see:
- Title: "Voice Detection"
- Language dropdown with 5 options
- File upload input
- "Analyze Voice" button
- Purple gradient background

### 10. Test Frontend Elements
- ✓ Language dropdown works (can select all 5)
- ✓ File input accepts audio files
- ✓ Button is clickable
- ✓ Design is responsive
- ✓ No console errors (press F12)

---

## 🧪 API Testing

### 11. Generate Test Audio
```bash
python test_api.py
```

This will:
1. ✓ Check API health
2. ✓ Create synthetic test audio files
3. ✓ Send requests to API
4. ✓ Verify responses
5. ✓ Clean up test files
6. ✓ Print summary report

Expected summary:
```
============================================================
Test Summary
============================================================
✓ PASS: test_ai_english.wav
✓ PASS: test_human_english.wav
✓ PASS: test_ai_tamil.wav
✓ PASS: test_human_tamil.wav

Total: 4/4 tests passed
```

### 12. Manual API Test
```bash
python example_usage.py your_audio_file.mp3 english
```

✓ Should output:
```
Analyzing: your_audio_file.mp3
Language: english
------------------------------------------------------------

✓ Classification: Human-Generated
  Confidence: 82.34%
  Language: English
  Explanation: Audio exhibits natural human speech characteristics
  Timestamp: 2026-02-03T...
```

---

## 🎯 Complete System Test

### 13. End-to-End Test

**Step 1**: Ensure backend is running
```bash
# Terminal 1
cd .venv/backends
python app.py
```

**Step 2**: Test with a real audio file
```bash
# Terminal 2
python example_usage.py /path/to/audio.mp3 english
```

**Step 3**: Or use the web interface
- Open `index.html`
- Select language
- Upload audio
- Click "Analyze Voice"
- ✓ Should show results

---

## ✅ Success Criteria

Your system is working correctly if:

### Backend ✓
- [ ] Server starts without errors
- [ ] Health endpoint responds
- [ ] Homepage endpoint responds
- [ ] CORS headers are present
- [ ] API processes audio files
- [ ] Returns JSON responses
- [ ] Handles errors gracefully

### Frontend ✓
- [ ] HTML loads in browser
- [ ] Styling displays correctly
- [ ] Language dropdown works
- [ ] File upload works
- [ ] Button is clickable
- [ ] Results display after upload
- [ ] Error messages appear for invalid input
- [ ] Mobile responsive design works

### API Integration ✓
- [ ] Base64 encoding works
- [ ] Audio decoding works
- [ ] Feature extraction works
- [ ] Classification works
- [ ] Confidence scores are reasonable (0.5-0.99)
- [ ] Explanations are descriptive
- [ ] Timestamps are correct

### Error Handling ✓
- [ ] Handles missing audio
- [ ] Handles invalid audio format
- [ ] Handles oversized files
- [ ] Handles invalid language
- [ ] Handles connection errors
- [ ] Provides clear error messages

---

## 🐛 Common Issues & Fixes

### Issue: "Connection refused" on 127.0.0.1:5000
**Fix**: 
- Ensure backend is running: `python app.py`
- Check port 5000 is not in use: `netstat -ano | findstr :5000`

### Issue: Frontend won't load
**Fix**:
- Use HTTP server: `python -m http.server 8000 --directory .venv/frontends`
- Or open file directly in browser

### Issue: Audio upload fails
**Fix**:
- Check file format (MP3, WAV, OGG, FLAC)
- Check file size (max 50MB)
- Ensure audio is at least 0.5 seconds long
- Try converting with: `ffmpeg -i input.mp3 -c:a libmp3lame -q:a 9 output.mp3`

### Issue: "ModuleNotFoundError: No module named 'librosa'"
**Fix**:
```bash
pip install librosa
```

### Issue: CORS errors in browser
**Fix**:
- Verify `CORS(app)` is in app.py
- Use HTTP server instead of file:// protocol
- Check browser console (F12) for specific error

---

## 📊 Performance Verification

### 14. Measure Response Times

```bash
# Create a test file
python -c "
import time
import requests
import base64
import numpy as np
from scipy.io import wavfile

# Create test audio
sr = 22050
duration = 2
t = np.linspace(0, duration, int(sr * duration))
signal = np.int16(np.sin(2 * np.pi * 440 * t) * 32767)
wavfile.write('perf_test.wav', sr, signal)

# Measure API time
with open('perf_test.wav', 'rb') as f:
    b64 = base64.b64encode(f.read()).decode()

start = time.time()
response = requests.post(
    'http://127.0.0.1:5000/detect',
    json={'audio': b64, 'language': 'english'},
    timeout=30
)
elapsed = time.time() - start

print(f'Response time: {elapsed:.2f} seconds')
print(f'Status: {response.status_code}')
print(f'Result: {response.json()[\"classification\"]}')
"
```

✓ Expected: 1-2 seconds response time

---

## 🔍 Debug Checklist

If something doesn't work:

### Enable Detailed Logging
```python
# In app.py, add:
logging.basicConfig(level=logging.DEBUG)
```

### Check Browser Console
```
Press F12 → Console tab → Look for red errors
```

### Check API Logs
```
Look at terminal where backend is running
Should show: INFO:werkzeug:POST /detect ... 200
```

### Verify Request Format
```bash
# Test with minimal request
curl -X POST http://127.0.0.1:5000/detect \
  -H "Content-Type: application/json" \
  -d '{"audio":"SGVsbG8gV29ybGQ=","language":"english"}'
```

### Check Python Syntax
```bash
python -m py_compile .venv/backends/app.py
echo $?  # Should output 0 if no syntax errors
```

---

## 📈 Feature Verification

### 15. Verify All Languages Work
```bash
for lang in english tamil hindi malayalam telugu; do
  python example_usage.py test_audio.mp3 $lang
done
```

### 16. Verify Classification Accuracy
Test with known samples:
- [ ] Natural human speech → "Human-Generated"
- [ ] TTS/AI voice → "AI-Generated"
- [ ] Confidence scores > 0.5

### 17. Verify Error Handling
- [ ] No audio → Error message
- [ ] Invalid format → Error message
- [ ] File too large → Error message
- [ ] Wrong language → Error message
- [ ] Bad request → Error message

---

## 🎓 Final Verification

### 18. Documentation Check
- [ ] README.md exists and is readable
- [ ] QUICKSTART.md provides clear instructions
- [ ] API endpoints are documented
- [ ] Code has helpful comments
- [ ] Examples are provided

### 19. Code Quality Check
```bash
# Check for syntax errors
python -m py_compile .venv/backends/app.py

# Check dependencies
pip check
```

### 20. System Ready Check
- [ ] Backend starts cleanly
- [ ] Frontend loads properly
- [ ] API responds to requests
- [ ] Audio processing works
- [ ] Results are accurate
- [ ] Errors are handled
- [ ] Documentation is complete

---

## ✨ Verification Report Template

Use this to document your verification:

```
System Verification Report
==========================
Date: ______________
Tested By: ______________

Backend:
- [ ] Python version: ____________
- [ ] Dependencies installed: Yes / No
- [ ] Server starts: Yes / No
- [ ] Health endpoint works: Yes / No

Frontend:
- [ ] HTML loads: Yes / No
- [ ] Interface renders: Yes / No
- [ ] All controls work: Yes / No

API:
- [ ] Processes audio: Yes / No
- [ ] Returns JSON: Yes / No
- [ ] Classification works: Yes / No
- [ ] Confidence scores present: Yes / No

Overall Status:
[ ] Working perfectly
[ ] Works with minor issues
[ ] Has significant issues
[ ] Not working

Notes:
_________________________________
_________________________________

Signed: ________________________
```

---

## 🏁 Ready to Deploy?

Once all checks pass:

1. ✅ Code is ready for production
2. ✅ Documentation is complete
3. ✅ Testing is comprehensive
4. ✅ Error handling is robust
5. ✅ Performance is acceptable

**Your system is production-ready!** 🚀

---

## 📞 Need Help?

If verification fails:

1. **Check logs** - Both backend terminal and browser console (F12)
2. **Read documentation** - See README.md for detailed help
3. **Run test suite** - `python test_api.py`
4. **Verify setup** - Follow QUICKSTART.md step by step
5. **Restart everything** - Kill processes and start fresh

---

**Good luck! Your AI Voice Detection system is ready! 🎙️**
