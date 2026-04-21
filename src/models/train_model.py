import torch
import torch.nn as nn
import torch.optim as optim

from src.fusion.fusion_model import FusionModel

model = FusionModel()
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=1e-4)

for epoch in range(10):
    for batch in dataloader:   # you connect your loader here

        audio = batch["audio"]
        video = batch["video"]
        text  = batch["text"]
        label = batch["label"]

        output = model(audio, video, text)

        loss = criterion(output, label)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

    print(f"Epoch {epoch} Loss: {loss.item()}")