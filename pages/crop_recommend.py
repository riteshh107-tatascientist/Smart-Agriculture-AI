import streamlit as st
from crop_logic import recommend_crop
from utils.ui import apply_ui, close_ui
from utils.music import play_music

apply_ui()
play_music()
st.title("Crop Recommendation")

temp = st.number_input("Temperature")
humidity = st.number_input("Humidity")

if st.button("Suggest"):
    st.success(recommend_crop(temp, humidity))

close_ui()