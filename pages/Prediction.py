import streamlit as st
import joblib
from utils.ui import apply_ui, close_ui
from utils.music import play_music

apply_ui()
play_music()
model = joblib.load("model.pkl")

st.title("🤖 Price Prediction")

state = st.number_input("STATE code")
commodity = st.number_input("Commodity code")
market = st.number_input("Market code")

day = st.slider("Day",1,31)
month = st.slider("Month",1,12)
year = st.slider("Year",2020,2030)

min_price = st.number_input("Min Price")
max_price = st.number_input("Max Price")

if st.button("Predict"):
    result = model.predict([[state,commodity,market,day,month,year,min_price,max_price]])
    st.success(f"Predicted Modal Price: ₹ {result[0]:.2f}")
close_ui()