import streamlit as st
from utils.ui import apply_ui, close_ui
from utils.music import play_music

apply_ui()
play_music()
st.title("🌐 My Social Media Links")

st.markdown("""
<div class="glass">
<h3>Connect with me 👇</h3>

<a href="https://www.linkedin.com/in/ritesh-singh-a91866402?utm_source=share_via&utm_content=profile&utm_medium=member_android" target="_blank">🔗 LinkedIn</a><br><br>
<a href="https://github.com/riteshh107-tatascientist" target="_blank">💻 GitHub</a><br><br>
<a href="https://instagram.com" target="_blank">📸 Instagram</a><br><br>

</div>
""", unsafe_allow_html=True)
close_ui()