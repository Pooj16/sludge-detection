import streamlit as st
import torch

from src.fusion.fusion_model import FusionModel
from src.audio.audio_features import extract_audio_spectrogram
from src.video.video_features import extract_video_frames
from src.text.text_processing import extract_text_tensor

st.title("Sludge Detection System")

# load model
model = FusionModel()
model.eval()

audio_file = st.file_uploader("Upload Audio (.wav)")
video_file = st.file_uploader("Upload Video (.mp4)")
text_file = st.file_uploader("Upload Text (.json)")

if st.button("Predict"):
    if audio_file and video_file and text_file:

        # save temp files
        with open("temp.wav", "wb") as f:
            f.write(audio_file.read())

        with open("temp.mp4", "wb") as f:
            f.write(video_file.read())

        with open("temp.json", "wb") as f:
            f.write(text_file.read())

        # extract features
        audio = extract_audio_spectrogram("temp.wav").unsqueeze(0)
        video = extract_video_frames("temp.mp4").mean(dim=0).unsqueeze(0)
        text = extract_text_tensor("temp.json").unsqueeze(0)

        # predict
        with torch.no_grad():
            output = model(audio, video, text)
            pred = torch.argmax(output, dim=1).item()

        result = "Sludge ❌" if pred == 1 else "Non-Sludge ✅"
        st.success(f"Prediction: {result}")