import streamlit as st
import pandas as pd
from utils.ui import apply_ui, close_ui
from utils.music import play_music

apply_ui()
play_music()
df = pd.read_csv("cleaned_crop_data.csv")

st.title("Market Analysis")

st.bar_chart(df.groupby("Commodity")["Modal_Price"].mean())
close_ui()