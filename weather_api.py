import requests
import streamlit as st

def get_weather(city):
    API_KEY = st.secrets["WEATHER_API_KEY"]   # 🔐 secure

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    res = requests.get(url).json()

    # ⚠️ error handling
    if res.get("cod") != 200:
        return {"error": "City not found or API issue"}

    return {
        "temp": res["main"]["temp"],
        "humidity": res["main"]["humidity"],
        "wind": res["wind"]["speed"],
        "condition": res["weather"][0]["description"]
    }