import streamlit as st
import pandas as pd
from utils.ui import apply_ui, close_ui
from utils.music import play_music

apply_ui()
play_music()
st.title("📈 Insights")

df = pd.read_csv(r"D:\cleaned_crop_data.csv")

st.write("Top Crops by Price")
st.bar_chart(df.groupby('Commodity')['Modal_Price'].mean())
close_ui()