from flask import Flask, request, jsonify
from flask_cors import CORS
import base64
import numpy as np
import librosa
import soundfile as sf
import io
import logging
from datetime import datetime
import json

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Supported languages
SUPPORTED_LANGUAGES = {
    "tamil": "Tamil",
    "english": "English",
    "hindi": "Hindi",
    "malayalam": "Malayalam",
    "telugu": "Telugu"
}

# ---------- HOME ROUTE ----------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "running",
        "message": "AI-Generated Voice Detection API",
        "supported_languages": list(SUPPORTED_LANGUAGES.keys()),
        "version": "1.0"
    })

# ---------- AUDIO FEATURE EXTRACTION ----------
def extract_features(audio_bytes):
    """Extract audio features for AI/Human classification"""
    try:
        # Load audio from bytes
        audio_data, sr = sf.read(io.BytesIO(audio_bytes))
        
        # Convert stereo to mono
        if len(audio_data.shape) > 1:
            audio_data = np.mean(audio_data, axis=1)
        
        # Ensure audio length is sufficient
        if len(audio_data) < sr * 0.5:  # At least 0.5 seconds
            return None
        
        # Extract features
        features = {}
        
        # 1. Zero Crossing Rate (ZCR)
        zcr = librosa.feature.zero_crossing_rate(audio_data)
        features['zcr_mean'] = float(np.mean(zcr))
        features['zcr_std'] = float(np.std(zcr))
        
        # 2. Spectral Centroid
        spec_centroid = librosa.feature.spectral_centroid(y=audio_data, sr=sr)
        features['spec_centroid_mean'] = float(np.mean(spec_centroid))
        features['spec_centroid_std'] = float(np.std(spec_centroid))
        
        # 3. Spectral Rolloff
        spec_rolloff = librosa.feature.spectral_rolloff(y=audio_data, sr=sr)
        features['spec_rolloff_mean'] = float(np.mean(spec_rolloff))
        features['spec_rolloff_std'] = float(np.std(spec_rolloff))
        
        # 4. MFCC (Mel-Frequency Cepstral Coefficients)
        mfcc = librosa.feature.mfcc(y=audio_data, sr=sr, n_mfcc=13)
        features['mfcc_mean'] = float(np.mean(mfcc))
        features['mfcc_std'] = float(np.std(mfcc))
        
        # 5. RMS Energy
        rms = librosa.feature.rms(y=audio_data)
        features['rms_mean'] = float(np.mean(rms))
        features['rms_std'] = float(np.std(rms))
        
        # 6. Chroma features
        chroma = librosa.feature.chroma_stft(y=audio_data, sr=sr)
        features['chroma_mean'] = float(np.mean(chroma))
        features['chroma_std'] = float(np.std(chroma))
        
        return features
    
    except Exception as e:
        logger.error(f"Error extracting features: {str(e)}")
        return None

# ---------- AI VOICE DETECTION FUNCTION ----------
def classify_voice(features):
    """
    Classify voice as AI-Generated or Human-Generated based on features
    Uses heuristic-based detection based on known characteristics
    """
    if features is None:
        return "Unknown", 0.0, "Unable to process audio"
    
    try:
        # AI-generated voices typically have:
        # - Unnaturally consistent features
        # - Specific patterns in ZCR and spectral characteristics
        # - Less variation in MFCC
        # - Specific formant patterns
        
        zcr_mean = features['zcr_mean']
        spec_centroid = features['spec_centroid_mean']
        mfcc_std = features['mfcc_std']
        chroma_std = features['chroma_std']
        
        # Calculate AI probability score
        ai_score = 0.0
        reasons = []
        
        # High ZCR with high centroid suggests synthesis
        if zcr_mean > 0.12 and spec_centroid > 3000:
            ai_score += 0.3
            reasons.append("High frequency synthesis patterns detected")
        
        # Low MFCC variation suggests artificial generation
        if mfcc_std < 1.5:
            ai_score += 0.25
            reasons.append("Unnaturally consistent spectral characteristics")
        
        # Very low chroma variation (typical in TTS)
        if chroma_std < 0.15:
            ai_score += 0.2
            reasons.append("Typical TTS spectral footprint detected")
        
        # Natural variation indicators
        if mfcc_std > 2.5:
            ai_score -= 0.2
            reasons = [r for r in reasons if "spectral" not in r.lower()]
        
        if chroma_std > 0.25:
            ai_score -= 0.15
            reasons = [r for r in reasons if "TTS" not in r]
        
        # Normalize score to 0-1 range
        ai_score = max(0.0, min(1.0, ai_score + 0.5))
        
        # Determine classification
        if ai_score > 0.6:
            classification = "AI-Generated"
            confidence = ai_score
            if not reasons:
                explanation = "Audio exhibits characteristics consistent with AI-generated speech synthesis"
            else:
                explanation = "; ".join(reasons)
        else:
            classification = "Human-Generated"
            confidence = 1 - ai_score
            if not reasons:
                explanation = "Audio exhibits natural human speech characteristics"
            else:
                explanation = "Natural speech patterns detected: consistent with human voice"
        
        return classification, float(confidence), explanation
    
    except Exception as e:
        logger.error(f"Error in classification: {str(e)}")
        return "Unknown", 0.0, "Classification error occurred"

# ---------- DETECTION API ----------
@app.route("/detect", methods=["POST"])
def detect():
    """
    POST endpoint for voice detection
    Expected JSON: {
        "audio": "<base64-encoded MP3>",
        "language": "english" | "tamil" | "hindi" | "malayalam" | "telugu"
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                "error": "No JSON data provided",
                "status": "error"
            }), 400
        
        # Validate audio input
        if "audio" not in data:
            return jsonify({
                "error": "Missing 'audio' field",
                "status": "error"
            }), 400
        
        audio_base64 = data["audio"]
        language = data.get("language", "unknown").lower()
        
        # Validate language
        if language not in SUPPORTED_LANGUAGES and language != "unknown":
            return jsonify({
                "error": f"Unsupported language: {language}. Supported: {list(SUPPORTED_LANGUAGES.keys())}",
                "status": "error"
            }), 400
        
        # Decode audio
        try:
            audio_bytes = base64.b64decode(audio_base64)
        except Exception as e:
            return jsonify({
                "error": "Invalid Base64 encoding",
                "status": "error",
                "details": str(e)
            }), 400
        
        # Validate audio size (max 50MB)
        if len(audio_bytes) > 50 * 1024 * 1024:
            return jsonify({
                "error": "Audio file too large (max 50MB)",
                "status": "error"
            }), 413
        
        # Extract features
        features = extract_features(audio_bytes)
        if features is None:
            return jsonify({
                "error": "Unable to process audio. Ensure audio is valid MP3/WAV format.",
                "status": "error"
            }), 400
        
        # Classify voice
        classification, confidence, explanation = classify_voice(features)
        
        return jsonify({
            "status": "success",
            "language": SUPPORTED_LANGUAGES.get(language, language),
            "classification": classification,
            "confidence_score": round(confidence, 4),
            "explanation": explanation,
            "timestamp": datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        logger.error(f"Error in /detect endpoint: {str(e)}")
        return jsonify({
            "error": "Internal server error",
            "status": "error",
            "details": str(e)
        }), 500

# ---------- HEALTH CHECK ENDPOINT ----------
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "Voice Detection API",
        "timestamp": datetime.now().isoformat()
    }), 200

# ---------- ERROR HANDLERS ----------
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Endpoint not found",
        "status": "error"
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "error": "Internal server error",
        "status": "error"
    }), 500

if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000, use_reloader=False)
