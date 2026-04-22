import torch
import torch.nn as nn

class TextModel(nn.Module):
    def __init__(self, vocab_size=10000):
        super().__init__()

        self.embedding = nn.Embedding(vocab_size, 128)
        self.lstm = nn.LSTM(128, 128, batch_first=True)

    def forward(self, x):
        x = self.embedding(x)
        _, (h, _) = self.lstm(x)
        return h[-1]   # final hidden state