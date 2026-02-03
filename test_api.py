#!/usr/bin/env python3
"""
Test script for Voice Detection API
Generates a test audio file and sends it to the API
"""

import requests
import base64
import numpy as np
from scipy.io import wavfile
import os
import json

def create_test_audio(filename, duration=2, sr=22050, ai_generated=False):
    """Create a test audio file (WAV or MP3)"""
    t = np.linspace(0, duration, int(sr * duration))
    
    if ai_generated:
        # Create synthetic-sounding audio (smooth sine wave)
        signal = np.sin(2 * np.pi * 440 * t) * 0.3  # A note
        signal += np.sin(2 * np.pi * 880 * t) * 0.1  # Harmonic
    else:
        # Create more natural-sounding audio (complex waveform)
        signal = np.sin(2 * np.pi * 440 * t) * 0.3
        signal += np.sin(2 * np.pi * 220 * t) * 0.2
        signal += np.random.normal(0, 0.02, len(signal))  # Add noise
        signal += np.sin(2 * np.pi * 800 * t) * 0.1
    
    # Normalize
    signal = np.int16(signal * 32767)
    
    # Save as WAV
    wavfile.write(filename, sr, signal)
    print(f"Created test audio: {filename}")
    return filename

def encode_audio_to_base64(filepath):
    """Encode audio file to base64"""
    with open(filepath, 'rb') as f:
        return base64.b64encode(f.read()).decode('utf-8')

def test_api(audio_file, language, is_ai=False):
    """Test the API with an audio file"""
    api_url = "http://127.0.0.1:5000/detect"
    
    print(f"\n{'='*60}")
    print(f"Testing with: {audio_file}")
    print(f"Language: {language}")
    print(f"Expected: {'AI-Generated' if is_ai else 'Human-Generated'}")
    print(f"{'='*60}")
    
    try:
        # Encode audio
        audio_base64 = encode_audio_to_base64(audio_file)
        
        # Make request
        response = requests.post(
            api_url,
            json={
                "audio": audio_base64,
                "language": language
            },
            timeout=30
        )
        
        # Parse response
        data = response.json()
        
        if response.status_code == 200:
            print(f"✓ Status: SUCCESS")
            print(f"  Classification: {data['classification']}")
            print(f"  Confidence: {data['confidence_score']:.2%}")
            print(f"  Language: {data['language']}")
            print(f"  Explanation: {data['explanation']}")
            return True
        else:
            print(f"✗ Status: ERROR ({response.status_code})")
            print(f"  Error: {data.get('error', 'Unknown error')}")
            return False
    
    except Exception as e:
        print(f"✗ Exception: {str(e)}")
        return False

def test_health():
    """Test API health endpoint"""
    try:
        response = requests.get("http://127.0.0.1:5000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✓ API Health: {data['status']}")
            return True
        else:
            print(f"✗ API Health Check Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Cannot connect to API: {str(e)}")
        return False

def main():
    print("="*60)
    print("Voice Detection API Test Suite")
    print("="*60)
    
    # Check API health
    if not test_health():
        print("\n⚠️  API is not running. Please start it first:")
        print("   python .venv/backends/app.py")
        return
    
    # Create test audio files
    test_files = [
        ("test_ai_english.wav", "english", True),
        ("test_human_english.wav", "english", False),
        ("test_ai_tamil.wav", "tamil", True),
        ("test_human_tamil.wav", "tamil", False),
    ]
    
    results = []
    
    for filename, language, is_ai in test_files:
        # Create test audio
        create_test_audio(filename, duration=1, ai_generated=is_ai)
        
        # Test API
        success = test_api(filename, language, is_ai)
        results.append((filename, success))
        
        # Clean up
        if os.path.exists(filename):
            os.remove(filename)
    
    # Summary
    print(f"\n{'='*60}")
    print("Test Summary")
    print(f"{'='*60}")
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for filename, success in results:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"{status}: {filename}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
