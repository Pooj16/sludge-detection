# Quick Start Guide - Sludge Detection Project

## ✅ System Status

Your environment has been successfully set up with:
- **Python Environment:** Virtual Environment (.venv)
- **Python Version:** 3.14.0
- **Dependencies:** All installed ✓
  - PyTorch 2.1.0
  - LibROSA (audio processing)
  - OpenCV (video processing)
  - Streamlit (web interface)
  - Jupyter & IPython (notebooks)

---

## 🚀 3 Ways to Run Your Project

### **Option 1: Run Jupyter Notebook (EASIEST FOR BEGINNERS)**

```bash
cd "/Users/poojashivakumar16/Downloads/sludge detection"
jupyter notebook
```

Then:
1. Click on `notebooks/test.ipynb`
2. Click the **▶ Run** button for each cell
3. Watch the output below each cell

**What you'll see:**
- ✓ Loaded 2000 samples from data
- ✓ Feature extraction shapes
- ✓ Data types confirmation

---

### **Option 2: Train the Model**

```bash
cd "/Users/poojashivakumar16/Downloads/sludge detection"
python src/models/train_model.py
```

**What happens:**
- Loads 2000 samples
- Creates batches of 4 samples
- Trains for 10 epochs
- Shows loss at each epoch (should decrease)

**Expected output:**
```
Epoch 1, Loss: 0.6932
Epoch 2, Loss: 0.5847
Epoch 3, Loss: 0.4923
...
Epoch 10, Loss: 0.2341
```

---

### **Option 3: Web Application with Streamlit**

```bash
cd "/Users/poojashivakumar16/Downloads/sludge detection"
streamlit run app/app.py
```

**What opens:**
- Web browser at `http://localhost:8501`
- Upload audio, video, and text files
- Click "Predict"
- Get result: "Sludge ❌" or "Non-Sludge ✅"

---

## 📊 Project Architecture

```
Input Data (Audio + Video + Text)
    ↓
Feature Extraction
    ├─ Audio → MFCC Spectrogram (128x128)
    ├─ Video → 16 frames (224x224)
    └─ Text → Tokenized (50 tokens)
    ↓
FusionModel
    ├─ Audio Branch → 128 features
    ├─ Video Branch → 128 features
    └─ Text Branch → 128 features
    ↓
Fusion Layer → 2 classes
    ├─ Class 0: Non-Sludge ✅
    └─ Class 1: Sludge ❌
```

---

## ✅ Verification Checklist

Run these commands to verify everything works:

### 1. Check Data Loading
```bash
python -c "from src.utils.data_loader import load_samples; print(f'✓ Loaded {len(load_samples())} samples')"
```
**Expected:** ✓ Loaded 2000 samples

### 2. Check Model
```bash
python -c "from src.fusion.fusion_model import FusionModel; model = FusionModel(); print('✓ Model loaded')"
```
**Expected:** ✓ Model loaded

### 3. Check Feature Extraction
```bash
python -c "from src.utils.data_loader import load_samples; from src.utils.dataset import MultiModalDataset; d = MultiModalDataset(load_samples()[:1]); s = d[0]; print(f'✓ Audio: {s[\"audio\"].shape}, Video: {s[\"video\"].shape}, Text: {s[\"text\"].shape}')"
```
**Expected:** ✓ Audio: torch.Size([1, 128, 128]), Video: torch.Size([3, 224, 224]), Text: torch.Size([50])

---

## 🎯 Recommended Workflow

1. **Start with Jupyter Notebook** (to understand data)
   ```bash
   jupyter notebook notebooks/test.ipynb
   ```

2. **Train the Model** (to test training pipeline)
   ```bash
   python src/models/train_model.py
   ```

3. **Test Web App** (to verify inference)
   ```bash
   streamlit run app/app.py
   ```

4. **Commit Your Work**
   ```bash
   git add .
   git commit -m "test: verify all components work"
   git push origin main
   ```

---

## 📁 Key Files Explained

| File | Purpose |
|------|---------|
| `src/utils/data_loader.py` | Loads samples from JSON metadata |
| `src/utils/dataset.py` | MultiModalDataset class (features extraction) |
| `src/audio/audio_features.py` | Converts audio → MFCC spectrogram |
| `src/video/video_features.py` | Converts video → frame features |
| `src/text/text_processing.py` | Converts text → tokens |
| `src/fusion/fusion_model.py` | Main model combining all modalities |
| `src/models/train_model.py` | Training loop |
| `app/app.py` | Streamlit web interface |
| `notebooks/test.ipynb` | Testing & exploration notebook |

---

## 🔧 Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'src'"
**Solution:** Make sure you're in the project root directory
```bash
cd "/Users/poojashivakumar16/Downloads/sludge detection"
pwd  # Verify you're in the right place
```

### Problem: "FileNotFoundError: data/raw/audio/..."
**Solution:** Check if data files exist
```bash
ls -la data/raw/
ls -la data/raw/audio/ | head -5
ls -la data/raw/video/ | head -5
```

### Problem: Jupyter notebook won't start
**Solution:** Install missing kernel
```bash
pip install ipykernel ipython
python -m ipykernel install --user
```

### Problem: "CUDA out of memory" during training
**Solution:** Reduce batch size in `src/models/train_model.py` (line with `batch_size=4`)

---

## 📈 Data Information

- **Total Samples:** 2000
- **Classes:** 2 (Sludge / Non-Sludge)
- **Modalities:** 3 (Audio + Video + Text)
- **Data Format:**
  - Audio: `.wav` files
  - Video: `.mp4` files
  - Text: `.json` files with transcripts

---

## 🎉 Next Steps

1. ✅ Run the notebook to see data
2. ✅ Train the model to verify pipeline
3. ✅ Test the web app
4. ✅ Share with teammates on GitHub
5. ✅ Improve model architecture/hyperparameters

---

## 💡 Tips

- Run notebook cells one at a time to debug issues
- Watch for shape mismatches in feature extraction
- Monitor loss during training (should decrease)
- Save model checkpoints (not implemented yet)
- Add validation set (not implemented yet)

---

**Your project is ready to run! Start with Option 1 above.** 🚀
