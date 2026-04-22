from torch.utils.data import Dataset
from src.audio.audio_features import extract_audio_spectrogram
from src.video.video_features import extract_video_frames
from src.text.text_processing import extract_text_tensor

class MultiModalDataset(Dataset):
    def __init__(self, samples):
        self.samples = samples

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        s = self.samples[idx]

        audio = extract_audio_spectrogram(s["audio"])
        audio = audio.unsqueeze(0)

        video = extract_video_frames(s["video"])
        video = video.mean(dim=0)  # reduce frames
        video = video.unsqueeze(0)

        text = extract_text_tensor(s["text"])

        label = s["label"]

        return {
            "audio": audio,
            "video": video,
            "text": text,
            "label": label
        }