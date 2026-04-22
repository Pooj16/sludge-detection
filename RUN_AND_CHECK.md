# How to Run & Check the Sludge Detection Project

## Prerequisites ✅
All dependencies have been installed:
- PyTorch
- LibROSA (audio processing)
- OpenCV (video processing)
- Streamlit (web interface)
- And more...

---

## Method 1: Run Jupyter Notebook (Recommended for Testing)

### Step 1: Start Jupyter
```bash
cd "/Users/poojashivakumar16/Downloads/sludge detection"
jupyter notebook
```

### Step 2: Open notebooks/test.ipynb
- Click on `notebooks/test.ipynb`
- This will load your test notebook

### Step 3: Run the Cells
The notebook contains:
```python
from src.utils.data_loader import load_samples
from src.utils.dataset import MultiModalDataset

samples = load_samples()
dataset = MultiModalDataset(samples)
sample = dataset[0]

print("Audio shape:", sample["audio"].shape)
print("Video shape:", sample["video"].shape)
print("Text shape:", sample["text"].shape)
print("Label:", sample["label"])
```

**What this does:**
1. Loads all samples from your data
2. Creates a dataset
3. Gets the first sample
4. Prints shapes to verify data is loaded correctly

---

## Method 2: Train the Model

### Step 1: Run Training Script
```bash
cd "/Users/poojashivakumar16/Downloads/sludge detection"
python src/models/train_model.py
```

**This will:**
- Load training data
- Train the FusionModel for 10 epochs
- Print loss at each epoch
- Save trained model (optional - add code to save)

**Expected Output:**
```
Epoch 1, Loss: 0.6932
Epoch 2, Loss: 0.5847
Epoch 3, Loss: 0.4923
...
Epoch 10, Loss: 0.2341
```

---

## Method 3: Run Streamlit Web App (For Inference)

### Step 1: Start Streamlit
```bash
cd "/Users/poojashivakumar16/Downloads/sludge detection"
streamlit run app/app.py
```

### Step 2: Access the Web Interface
- Opens in browser at: `http://localhost:8501`
- Upload audio, video, and text files
- Click "Predict"
- Get predictions: "Sludge ❌" or "Non-Sludge ✅"

---

## Method 4: Run Tests from Terminal

### Test 1: Check Data Loading
```bash
cd "/Users/poojashivakumar16/Downloads/sludge detection"
python -c "
from src.utils.data_loader import load_samples
samples = load_samples()
print(f'Loaded {len(samples)} samples')
print(f'First sample keys: {list(samples[0].keys())}')
"
```

### Test 2: Check Feature Extraction
```bash
python -c "
from src.audio.audio_features import extract_audio_spectrogram
import os

# Check if audio files exist
audio_dir = 'data/raw/audio'
if os.path.exists(audio_dir):
    print('Audio directory exists ✓')
else:
    print('Audio directory missing ✗')
"
```

### Test 3: Check Model Import
```bash
python -c "
from src.fusion.fusion_model import FusionModel
import torch

model = FusionModel()
print('FusionModel loaded successfully ✓')
print(model)
"
```

---

## Complete Workflow (From Scratch)

### 1️⃣ Environment Setup
```bash
# Navigate to project
cd "/Users/poojashivakumar16/Downloads/sludge detection"

# Activate virtual environment (if not already)
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2️⃣ Test Data Loading
```bash
python -c "
from src.utils.data_loader import load_samples
from src.utils.dataset import MultiModalDataset

samples = load_samples()
print(f'✓ Loaded {len(samples)} samples')

dataset = MultiModalDataset(samples)
print(f'✓ Created dataset with {len(dataset)} items')

try:
    sample = dataset[0]
    print(f'✓ Audio shape: {sample[\"audio\"].shape}')
    print(f'✓ Video shape: {sample[\"video\"].shape}')
    print(f'✓ Text shape: {sample[\"text\"].shape}')
    print(f'✓ Label: {sample[\"label\"]}')
except Exception as e:
    print(f'✗ Error loading sample: {e}')
"
```

### 3️⃣ Train Model
```bash
python src/models/train_model.py
```

### 4️⃣ Test Inference
```bash
streamlit run app/app.py
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'src'"
**Solution:** Run from project root directory
```bash
cd "/Users/poojashivakumar16/Downloads/sludge detection"
```

### Issue: "FileNotFoundError: data/raw/audio/..."
**Solution:** Check if data files exist
```bash
ls -la data/raw/audio/
ls -la data/raw/video/
ls -la data/raw/text/
```

### Issue: "No such file or directory: .venv"
**Solution:** Create and configure virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Issue: CUDA/GPU not available
**Solution:** Model will automatically use CPU
```bash
# Check in train_model.py - line says:
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
```

---

## Verification Checklist

- [ ] Python environment configured
- [ ] Dependencies installed (`pip list | grep torch`)
- [ ] Data files present (`ls data/raw/`)
- [ ] Code imports work (`python -c "from src.fusion.fusion_model import FusionModel"`)
- [ ] Notebook runs without errors
- [ ] Model trains (loss decreases)
- [ ] Streamlit app launches

---

## Quick Command Reference

| Task | Command |
|------|---------|
| Test data loading | `python -c "from src.utils.data_loader import load_samples; print(len(load_samples()))"` |
| Train model | `python src/models/train_model.py` |
| Run web app | `streamlit run app/app.py` |
| Run notebook | `jupyter notebook notebooks/test.ipynb` |
| Check GPU | `python -c "import torch; print(torch.cuda.is_available())"` |

---

## Next Steps

1. **Run the notebook** to verify data loading works
2. **Train the model** to see if training pipeline works
3. **Test inference** with sample data
4. **Commit your work** to GitHub:
   ```bash
   git add .
   git commit -m "feat: verify project setup and dependencies"
   git push origin main
   ```

---

**Ready to get started? Pick any method above and run it!** 🚀
