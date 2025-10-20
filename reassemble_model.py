#!/usr/bin/env python3
"""
Script to reassemble the split model archive parts into the complete tar.gz file.

Usage:
    python reassemble_model.py
"""
import os
import glob
from pathlib import Path

def reassemble_model():
    print("🔧 Reassembling whisper model archive from parts...")
    print()
    
    # Find all part files
    parts = sorted(glob.glob("whisper-small-model.tar.gz.part-*"))
    
    if not parts:
        print("❌ Error: No part files found!")
        print("   Looking for: whisper-small-model.tar.gz.part-*")
        return False
    
    print(f"✓ Found {len(parts)} part files:")
    for part in parts:
        size_mb = os.path.getsize(part) / (1024**2)
        print(f"  - {part} ({size_mb:.1f} MB)")
    print()
    
    output_file = "whisper-small-model.tar.gz"
    
    # Check if output already exists
    if os.path.exists(output_file):
        print(f"⚠️  {output_file} already exists. Removing it...")
        os.remove(output_file)
    
    print(f"📦 Combining parts into {output_file}...")
    
    try:
        with open(output_file, 'wb') as outfile:
            for part in parts:
                print(f"   Adding {os.path.basename(part)}...")
                with open(part, 'rb') as infile:
                    outfile.write(infile.read())
        
        # Verify the output file
        final_size = os.path.getsize(output_file) / (1024**2)
        print()
        print(f"✅ Successfully created {output_file}")
        print(f"   Final size: {final_size:.1f} MB")
        print()
        print("Next step: Run 'python setup_offline_model.py' to install the model")
        return True
        
    except Exception as e:
        print(f"❌ Error reassembling files: {e}")
        return False

if __name__ == "__main__":
    try:
        success = reassemble_model()
        if not success:
            exit(1)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        raise

