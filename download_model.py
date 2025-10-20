#!/usr/bin/env python3
"""
Script to download and test the faster-whisper small model
"""
from faster_whisper import WhisperModel

def download_model():
    print("Downloading faster-whisper 'small' model...")
    print("This may take a few minutes depending on your internet connection.")
    print()
    
    # This will download the model if not already cached
    model = WhisperModel("small", device="cpu", compute_type="int8")
    
    print("✓ Model downloaded successfully!")
    print(f"Model: small")
    print(f"Device: cpu")
    print(f"Compute type: int8")
    print()
    print("Model is ready to use!")
    
    return model

if __name__ == "__main__":
    try:
        model = download_model()
        print("\nYou can now use this model in your applications.")
    except Exception as e:
        print(f"Error downloading model: {e}")
        raise

