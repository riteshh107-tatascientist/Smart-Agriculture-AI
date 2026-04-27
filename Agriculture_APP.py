import streamlit as st
from utils.ui import apply_ui, close_ui
from utils.music import play_music
from utils.ui import apply_ui, close_ui
from utils.music import play_music

apply_ui()
play_music()
st.title("🌾 Smart Agriculture AI Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="card">🌱 Crop Recommendation</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">📊 Market Analysis</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="card">🌦 Weather AI</div>', unsafe_allow_html=True)

st.markdown('<div class="card">🚀 AI Powered Agriculture System for Smart Farming</div>', unsafe_allow_html=True)


close_ui()