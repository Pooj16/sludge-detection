import librosa
import numpy as np
import torch

def extract_audio_spectrogram(audio_path, n_mels=128, max_len=128):
    y, sr = librosa.load(audio_path, sr=16000)

    spec = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=n_mels)
    spec = librosa.power_to_db(spec)

    # normalize
    spec = (spec - spec.mean()) / (spec.std() + 1e-6)

    # pad / truncate
    if spec.shape[1] < max_len:
        pad_width = max_len - spec.shape[1]
        spec = np.pad(spec, ((0, 0), (0, pad_width)))
    else:
        spec = spec[:, :max_len]

    # add channel dimension
    spec = np.expand_dims(spec, axis=0)

    return torch.tensor(spec, dtype=torch.float32)