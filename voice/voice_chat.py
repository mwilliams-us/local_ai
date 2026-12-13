import streamlit as st
import mlx_whisper
import ollama
import tempfile
import os

WHISPER_MODEL = "mlx-community/whisper-large-v3-mlx"
OLLAMA_MODEL = "gemma3:4b"

st.title("🎤")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing chat history
for message in st.session_state.messages:
    with st.chat_message[message["role"]]:
        st.markdown(message["content"])

# Audio input
audio_value = st.audio_input("Click the microphone to record your message")

if audio_value is not None:
    # Transcribe
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        f.write(audio_value.read())
        tmp_path = f.name
    with st.spinner("Transcribing..."):
        result = mlx_whisper.transcribe(tmp_path, path_or_hf_repo=WHISPER_MODEL)
        user_text = result["text"].strip()
    os.unlink(tmp_path)

    if not user_text:
        st.warning("No speech detected. Please try again.")
    else:
        # Show user message
        st.session_state.messages.append({"role": "user", "content": user_text})
        with st.chat_message("user"):
            st.markdown(user_text)

        # Get AI response with streaming
        with st.chat_message("assistant"):
                response_text = ""
                placeholder = st.empty()
                stream = ollama.chat(
                    model = OLLAMA_MODEL,
                    messages=st.session_state.messages,
                    stream=True,
                )
                for chunk in stream:
                    response_text += chunk["message"]["content"]
                    placeholder.markdown(response_text + " ")
                placeholder.markdown(response_text)

        st.session_state.messages.append({"role": "assistant", "content": response_text})

  