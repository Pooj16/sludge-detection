import torch
import torch.nn as nn
from src.audio.audio_model import AudioModel
from src.text.text_model import TextModel
from src.video.video_model import VideoModel

class FusionModel(nn.Module):
    def __init__(self):
        super().__init__()

        self.audio = AudioModel()
        self.text = TextModel()
        self.video = VideoModel()

        self.fc = nn.Sequential(
            nn.Linear(128*3, 128),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(128, 2)  # sludge / non-sludge
        )

    def forward(self, audio, video, text):
        a = self.audio(audio)
        v = self.video(video)
        t = self.text(text)

        fused = torch.cat([a, v, t], dim=1)
        return self.fc(fused)