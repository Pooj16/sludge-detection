import json
import torch

# simple word-to-index vocab (basic)
vocab = {}

def tokenize(text):
    words = text.lower().split()
    indices = []

    for word in words:
        if word not in vocab:
            vocab[word] = len(vocab) + 1
        indices.append(vocab[word])

    return indices


def extract_text_tensor(text_path, max_len=50):
    with open(text_path, "r") as f:
        data = json.load(f)

    # combine all segments
    full_text = " ".join([seg["text"] for seg in data["segments"]])

    tokens = tokenize(full_text)

    # pad / truncate
    if len(tokens) < max_len:
        tokens += [0] * (max_len - len(tokens))
    else:
        tokens = tokens[:max_len]

    return torch.tensor(tokens, dtype=torch.long)