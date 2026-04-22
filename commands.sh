#!/bin/bash
# Sludge Detection - Copy-Paste Commands

# ============================================
# SECTION 1: SETUP & VERIFICATION
# ============================================

# 1. Navigate to project
cd "/Users/poojashivakumar16/Downloads/sludge detection"

# 2. Check environment
echo "Current directory:"
pwd

echo "Python version:"
python --version

echo "Virtual environment activated:"
which python

# 3. Verify data exists
echo "Checking data files..."
ls -la data/raw/ | head -10

# ============================================
# SECTION 2: QUICK TESTS (RUN INDIVIDUALLY)
# ============================================

# Test 1: Data Loading
python -c "
from src.utils.data_loader import load_samples
samples = load_samples()
print(f'✓ SUCCESS: Loaded {len(samples)} samples')
"

# Test 2: Model Import
python -c "
from src.fusion.fusion_model import FusionModel
import torch
model = FusionModel()
print('✓ SUCCESS: FusionModel imported')
print(f'  Device: {\"CUDA\" if torch.cuda.is_available() else \"CPU\"}')
"

# Test 3: Full Pipeline (first 3 samples)
python -c "
from src.utils.data_loader import load_samples
from src.utils.dataset import MultiModalDataset

samples = load_samples()[:3]
dataset = MultiModalDataset(samples)

for i in range(len(dataset)):
    sample = dataset[i]
    print(f'Sample {i}:')
    print(f'  Audio: {sample[\"audio\"].shape}')
    print(f'  Video: {sample[\"video\"].shape}')
    print(f'  Text: {sample[\"text\"].shape}')
    print(f'  Label: {sample[\"label\"]}')
    print()
"

# ============================================
# SECTION 3: RUN THE APPLICATIONS
# ============================================

# Option A: Jupyter Notebook
jupyter notebook

# Option B: Train Model
python src/models/train_model.py

# Option C: Streamlit Web App
streamlit run app/app.py

# ============================================
# SECTION 4: GIT WORKFLOW
# ============================================

# Check git status
git status

# See changes
git diff

# Stage all changes
git add .

# Commit
git commit -m "test: verify project setup"

# Push to GitHub
git push origin main

# Create feature branch
git checkout -b feature/improvements

# After making changes on feature branch
git add .
git commit -m "feat: add improvements"
git push -u origin feature/improvements

# Switch back to main
git checkout main

# ============================================
# SECTION 5: ADVANCED COMMANDS
# ============================================

# Show commit history
git log --oneline -5

# Show all branches
git branch -a

# List installed packages
pip list | grep -E "torch|librosa|opencv|streamlit"

# Check total samples in data
ls data/raw/text/Sludge_* | wc -l
ls data/raw/text/Non_Sludge_* | wc -l

# Train with custom parameters (edit this)
python -c "
import torch
from src.models.train_model import *
# Modify and run training code
"

# ============================================
# NOTES
# ============================================
# - All commands assume you're in project root
# - Use 'python' not 'python3' (venv handles it)
# - Data has 2000 total samples
# - Training takes ~5-10 minutes on CPU
# - Web app runs at http://localhost:8501
