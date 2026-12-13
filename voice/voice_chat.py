import streamlit as st
import mlx_whisper
import tempfile
import os

WHISPER_MODEL = "mlx-community/whisper-large-v3-mlx"

st.title("🎤")

audio_value = st.audio_input("Click the microphone to record your message")

if audio_value is not None:
    # Save the WAV bytes to a temporary file for MLX Whisper
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        f.write(audio_value.read())
        tmp_path = f.name

    with st.spinner("Transcribing..."):
        result = mlx_whisper.transcribe(tmp_path, path_or_hf_repo=WHISPER_MODEL)
        transcript = result["text"].strip()

    os.unlink(tmp_path)

    st.success(f"**You said: {transcript}")

