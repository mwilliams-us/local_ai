import streamlit as st

st.title("Main Title")
st.header("Section Header")
st.subheader("Subsection")
st.write("General purpose text")
st.markdown("**Bold** and *italic*")
st.code("print('hello')", language="python")

# Single-line text
name = st.text_input("Your name:")

# Multi-line text
bio = st.text_area("Tell us about yourself:")

# Number input
age = st.number_input("Your age: ", min_value=0, max_value=150, value=25)

with st.sidebar:
    st.header("Settings")
    model = st.selectbox("Model:", ["gemma3:4b", "phi3:mini"])
    temperature = st.slider("Temperature:", 0.0, 2.0, 0.7)

# Checkbox
agree = st.checkbox("I agree to the terms")

# Radio buttons
choice = st.radio("Preferred language:", ["English", "Italian", "French"])


if st.button("Generate"):
    st.write("Generating response...")
    # Do something here

if st.button("Clear"):
    st.write("Cleared!")
