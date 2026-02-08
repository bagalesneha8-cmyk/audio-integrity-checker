import streamlit as st
import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

st.title("Audio Integrity Checker")

uploaded_file = st.file_uploader("Upload an audio file", type=["wav", "mp3"])

if uploaded_file is not None:
    st.audio(uploaded_file)

    # Load audio
    y, sr = librosa.load(uploaded_file, sr=None)

    # Take only first 0.05 seconds for clear waveform
    zoom_samples = int(0.05 * sr)
    y_zoom = y[:zoom_samples]

    st.subheader("Waveform Analysis (Zoomed View)")

    fig, ax = plt.subplots(figsize=(10, 3))
    librosa.display.waveshow(y_zoom, sr=sr, ax=ax)
    ax.set_title("Zoomed Audio Waveform")
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Amplitude")

    st.pyplot(fig)
