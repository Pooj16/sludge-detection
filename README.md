# Sludge Detection System

A multi-modal machine learning system that detects sludge in water samples using **audio**, **video**, and **text** data combined through a fusion model.

## 🚀 Quick Start

**New to this project?** Start here:

1. 📖 [**HOW_TO_RUN.md**](HOW_TO_RUN.md) - Complete guide to run the project
2. 🚀 [**QUICK_START.md**](QUICK_START.md) - 3 ways to run your code
3. 📊 [**FLOW_ANALYSIS.md**](FLOW_ANALYSIS.md) - Project architecture details

## 📋 What's Included

- **Data Pipeline:** Loads 2000 multi-modal samples
- **Feature Extraction:** Audio (MFCC), Video (frames), Text (tokens)
- **Fusion Model:** Combines 3 modalities for classification
- **Training:** Full training loop with PyTorch
- **Web App:** Streamlit interface for inference
- **Notebook:** Jupyter notebook for exploration

## 🛠️ Setup

```bash
# Clone repository
git clone https://github.com/Pooj16/sludge-detection.git
cd sludge-detection

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 🎯 How to Run

### Run Jupyter Notebook
```bash
jupyter notebook notebooks/test.ipynb
```

### Train Model
```bash
python src/models/train_model.py
```

### Launch Web App
```bash
streamlit run app/app.py
```

## 📊 Project Structure

```
src/
├── audio/          - Audio feature extraction
├── video/          - Video feature extraction  
├── text/           - Text processing
├── fusion/         - Fusion model architecture
├── models/         - Training pipeline
└── utils/          - Data loading utilities

app/                - Streamlit web interface
notebooks/          - Jupyter notebooks
data/               - Dataset (Git-ignored for size)
outputs/            - Results & predictions
```

## 🧪 Testing

Run individual component tests:

```bash
# Test data loading
python -c "from src.utils.data_loader import load_samples; print(f'{len(load_samples())} samples loaded')"

# Test model
python -c "from src.fusion.fusion_model import FusionModel; FusionModel()"

# Test all features
python -c "
from src.utils.data_loader import load_samples
from src.utils.dataset import MultiModalDataset
dataset = MultiModalDataset(load_samples())
print(f'Dataset created with {len(dataset)} samples')
"
```

## 🤝 Collaboration

This project uses Git feature branches for team collaboration:

```bash
# Create feature branch
git checkout -b feature/your-feature-name

# Make changes, commit, and push
git add .
git commit -m "feat: your changes"
git push -u origin feature/your-feature-name

# Create Pull Request on GitHub
```

**Note:** Data files are not tracked in Git (see `.gitignore`). Each collaborator should have their own copy locally.

## 📊 Data Information

- **Total Samples:** 2000
- **Classes:** 2 (Sludge / Non-Sludge)  
- **Modalities:** 
  - Audio: MFCC spectrograms (128×128)
  - Video: 16 frames (224×224 each)
  - Text: Tokenized (50 tokens)

## 🔧 Technologies

- **PyTorch** - Deep learning framework
- **LibROSA** - Audio processing
- **OpenCV** - Video processing
- **Streamlit** - Web interface
- **Jupyter** - Interactive notebooks

## 📈 Model Architecture

```
Audio Input → Audio Branch → [128 features]
Video Input → Video Branch → [128 features]  → Fusion Layer → Output (2 classes)
Text Input  → Text Branch  → [128 features]
```

## 📚 Documentation

- [HOW_TO_RUN.md](HOW_TO_RUN.md) - Detailed running instructions
- [QUICK_START.md](QUICK_START.md) - Quick reference guide
- [FLOW_ANALYSIS.md](FLOW_ANALYSIS.md) - Architecture explanation
- [RUN_AND_CHECK.md](RUN_AND_CHECK.md) - Complete workflow guide

## 💡 Next Steps

1. Read [HOW_TO_RUN.md](HOW_TO_RUN.md) for detailed setup
2. Run Jupyter notebook to explore data
3. Train model with your data
4. Deploy web app for inference
5. Contribute improvements via GitHub

## 📝 License

This project is open for team collaboration.

## ✨ Status

- ✅ Core code implemented
- ✅ Data pipeline ready
- ✅ Models configured  
- ⚠️ Needs trained model weights
- ⚠️ Needs production data files

---

**Ready to get started?** Open [HOW_TO_RUN.md](HOW_TO_RUN.md) now! 🚀
