# Faster-W

Whisper small model setup for offline use with faster-whisper.

## Contents

- `whisper-small-model.tar.gz.part-*` - Pre-downloaded Whisper small model split into 5 parts (426 MB total)
- `requirements.txt` - Python dependencies
- `download_model.py` - Script to download the model (requires internet)
- `reassemble_model.py` - Script to reassemble the split parts
- `setup_offline_model.py` - Script to set up the model from the archive (offline)

## Online Installation (with internet)

```bash
# Clone the repository
git clone https://github.com/oskaripsen/faster-w.git
cd faster-w

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download the model
python download_model.py
```

## Offline Installation (without internet)

For PCs without internet access, use the pre-packaged model:

```bash
# Clone this repository to the offline PC
git clone https://github.com/oskaripsen/faster-w.git
cd faster-w

# Create virtual environment (you'll need Python 3.8+ already installed)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies from local wheels (you'll need to package these separately)
# Or copy the venv folder from an online PC with the same OS/architecture

# Step 1: Reassemble the split model parts
python reassemble_model.py

# Step 2: Extract and set up the model
python setup_offline_model.py
```

## Usage

Once installed, you can use the model:

```python
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")
segments, info = model.transcribe("audio.mp3")

for segment in segments:
    print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}")
```

## Model Details

- **Model**: Whisper Small
- **Size**: 464 MB (426 MB compressed)
- **Device**: CPU optimized
- **Compute Type**: int8
- **Provider**: Systran/faster-whisper

