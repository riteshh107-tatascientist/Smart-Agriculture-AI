import streamlit as st
import os

def play_music():
    base_dir = os.path.dirname(os.path.dirname(__file__))  
    # goes from utils/ → main project folder

    file_path = os.path.join(base_dir, "pawan_singh.mp3")

    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            st.sidebar.audio(f.read(), format="audio/mp3")
    else:
        st.sidebar.error(f"❌ File not found at: {file_path}")