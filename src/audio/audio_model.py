import torch
import torch.nn as nn

class AudioModel(nn.Module):
    def __init__(self):
        super().__init__()

        self.cnn = nn.Sequential(
            nn.Conv2d(1, 16, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),

            nn.Conv2d(16, 32, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2)
        )

        # 🔥 adaptive pooling (same fix as video)
        self.pool = nn.AdaptiveAvgPool2d((1, 1))

        self.fc = nn.Linear(32, 128)

    def forward(self, x):
        x = self.cnn(x)
        x = self.pool(x)
        x = x.view(x.size(0), -1)
        return self.fc(x)