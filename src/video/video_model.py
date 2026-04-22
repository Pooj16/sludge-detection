import torch
import torch.nn as nn

class VideoModel(nn.Module):
    def __init__(self):
        super().__init__()

        self.cnn = nn.Sequential(
            nn.Conv2d(3, 16, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),

            nn.Conv2d(16, 32, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2)
        )

        # adaptive layer (VERY IMPORTANT 🔥)
        self.pool = nn.AdaptiveAvgPool2d((1, 1))

        self.fc = nn.Linear(32, 128)

    def forward(self, x):
        x = self.cnn(x)
        x = self.pool(x)           # makes shape fixed
        x = x.view(x.size(0), -1) # flatten
        return self.fc(x)