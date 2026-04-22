import cv2
import torch
import numpy as np

def extract_video_frames(video_path, max_frames=16, size=(224, 224)):
    cap = cv2.VideoCapture(video_path)

    frames = []
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if total_frames == 0:
        return torch.zeros((1, 3, size[0], size[1]))

    step = max(1, total_frames // max_frames)

    count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if count % step == 0:
            # resize
            frame = cv2.resize(frame, size)

            # normalize (0–1)
            frame = frame / 255.0

            # HWC → CHW
            frame = np.transpose(frame, (2, 0, 1))

            frames.append(frame)

        count += 1

    cap.release()

    # handle empty case
    if len(frames) == 0:
        return torch.zeros((1, 3, size[0], size[1]))

    # limit frames
    frames = frames[:max_frames]

    # convert to tensor
    frames = np.array(frames)
    frames = torch.tensor(frames, dtype=torch.float32)

    return frames