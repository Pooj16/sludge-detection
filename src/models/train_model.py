import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader

from src.fusion.fusion_model import FusionModel
from src.utils.data_loader import load_samples
from src.dataset import MultiModalDataset

# 🔹 Load data
samples = load_samples()
dataset = MultiModalDataset(samples)
dataloader = DataLoader(dataset, batch_size=4, shuffle=True)

# 🔹 Device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# 🔹 Model
model = FusionModel().to(device)
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=1e-4)

# 🔹 Training loop
for epoch in range(10):
    model.train()

    for batch in dataloader:
        audio = batch["audio"].to(device)
        video = batch["video"].to(device)
        text = batch["text"].to(device)
        label = batch["label"].to(device)

        output = model(audio, video, text)

        loss = criterion(output, label)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

    print(f"Epoch {epoch+1}, Loss: {loss.item():.4f}")