import base64, tempfile, librosa
import numpy as np

def extract_features(base64_audio):
    audio = base64.b64decode(base64_audio)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        f.write(audio)
        path = f.name

    y, sr = librosa.load(path, sr=None)
    mfcc = librosa.feature.mfcc(y=y, sr=sr)
    return np.mean(mfcc, axis=1)
