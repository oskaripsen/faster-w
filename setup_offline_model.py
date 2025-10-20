#!/usr/bin/env python3
"""
Script to set up the whisper model from the archived tar.gz file for offline use.

Usage:
    python setup_offline_model.py

This script will:
1. Extract the model archive
2. Place it in the correct HuggingFace cache directory
3. Verify the installation
"""
import os
import tarfile
import shutil
from pathlib import Path

def setup_offline_model():
    # Paths
    archive_path = Path("whisper-small-model.tar.gz")
    cache_dir = Path.home() / ".cache" / "huggingface" / "hub"
    
    print("🚀 Setting up Whisper small model for offline use...")
    print()
    
    # Check if archive exists
    if not archive_path.exists():
        print(f"❌ Error: {archive_path} not found!")
        print("Make sure the archive file is in the current directory.")
        return False
    
    print(f"✓ Found model archive: {archive_path}")
    print(f"  Size: {archive_path.stat().st_size / (1024**3):.2f} GB")
    print()
    
    # Create cache directory if it doesn't exist
    cache_dir.mkdir(parents=True, exist_ok=True)
    print(f"✓ Cache directory: {cache_dir}")
    print()
    
    # Extract the archive
    print("📦 Extracting model archive...")
    try:
        with tarfile.open(archive_path, "r:gz") as tar:
            tar.extractall(path=cache_dir)
        print("✓ Extraction complete!")
    except Exception as e:
        print(f"❌ Error extracting archive: {e}")
        return False
    
    print()
    
    # Verify installation
    model_path = cache_dir / "models--Systran--faster-whisper-small"
    if model_path.exists():
        print("✅ Model successfully installed!")
        print(f"   Location: {model_path}")
        print()
        print("🎉 You can now use faster-whisper offline!")
        print()
        print("Test it with:")
        print("   python download_model.py")
        return True
    else:
        print("❌ Error: Model directory not found after extraction")
        return False

if __name__ == "__main__":
    try:
        success = setup_offline_model()
        if success:
            print("\n✓ Setup complete! The model is ready to use.")
        else:
            print("\n❌ Setup failed. Please check the errors above.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        raise

