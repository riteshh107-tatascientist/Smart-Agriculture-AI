import os
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from utils.ui import apply_ui, close_ui
from utils.music import play_music

apply_ui()
play_music()

st.title("📊 EDA Dashboard")

# 🔥 FIXED PATH (IMPORTANT)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(BASE_DIR, "cleaned_crop_data.csv")

df = pd.read_csv(file_path)

st.dataframe(df.head())

fig, ax = plt.subplots()
df.groupby('month')['Modal_Price'].mean().plot(ax=ax)

st.pyplot(fig)
close_ui()