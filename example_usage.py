#!/usr/bin/env python3
"""
Simple example script for using the Voice Detection API
"""

import requests
import base64
import sys

def detect_voice(audio_file_path, language="english"):
    """
    Detect if voice in audio file is AI-generated or human-generated
    
    Args:
        audio_file_path (str): Path to audio file (MP3, WAV, etc.)
        language (str): Language code (english, tamil, hindi, malayalam, telugu)
    
    Returns:
        dict: API response with classification and confidence
    """
    
    # Read and encode audio file
    try:
        with open(audio_file_path, 'rb') as f:
            audio_bytes = f.read()
            audio_base64 = base64.b64encode(audio_bytes).decode('utf-8')
    except FileNotFoundError:
        print(f"Error: Audio file not found: {audio_file_path}")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None
    
    # Make API request
    try:
        response = requests.post(
            "http://127.0.0.1:5000/detect",
            json={
                "audio": audio_base64,
                "language": language
            },
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error: {response.status_code}")
            print(response.json())
            return None
    
    except requests.exceptions.ConnectionError:
        print("Error: Cannot connect to API. Make sure server is running:")
        print("  python .venv/backends/app.py")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    """
    Example usage
    """
    
    if len(sys.argv) < 2:
        print("Usage: python example_usage.py <audio_file> [language]")
        print("\nSupported languages:")
        print("  - english (default)")
        print("  - tamil")
        print("  - hindi")
        print("  - malayalam")
        print("  - telugu")
        print("\nExample:")
        print("  python example_usage.py sample.mp3 english")
        return
    
    audio_file = sys.argv[1]
    language = sys.argv[2] if len(sys.argv) > 2 else "english"
    
    print(f"Analyzing: {audio_file}")
    print(f"Language: {language}")
    print("-" * 60)
    
    result = detect_voice(audio_file, language)
    
    if result:
        print(f"\n✓ Classification: {result['classification']}")
        print(f"  Confidence: {result['confidence_score']:.2%}")
        print(f"  Language: {result['language']}")
        print(f"  Explanation: {result['explanation']}")
        print(f"  Timestamp: {result['timestamp']}")
    else:
        print("Failed to get result")

if __name__ == "__main__":
    main()
