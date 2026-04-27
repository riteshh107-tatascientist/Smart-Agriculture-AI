import streamlit as st
from utils.ui import apply_ui, close_ui
from utils.music import play_music
from weather_api import get_weather

apply_ui()
play_music()

st.title("🌦 Weather Intelligence Dashboard")

city = st.text_input("Enter City", "Siwan")

if st.button("Get Weather"):
    data = get_weather(city)

    col1, col2, col3 = st.columns(3)

    # 🌡 Temperature
    with col1:
        st.markdown(f"""
        <div class="card">
        🌡 <b>Temperature</b><br>
        {data['temp']} °C
        </div>
        """, unsafe_allow_html=True)

    # 💧 Humidity
    with col2:
        st.markdown(f"""
        <div class="card">
        💧 <b>Humidity</b><br>
        {data['humidity']} %
        </div>
        """, unsafe_allow_html=True)

    # 🌬 Wind
    with col3:
        st.markdown(f"""
        <div class="card">
        🌬 <b>Wind Speed</b><br>
        {data['wind']} m/s
        </div>
        """, unsafe_allow_html=True)

    # 🌤 Weather Condition
    st.markdown(f"""
    <div class="card">
    🌤 <b>Condition:</b> {data['condition']} <br>
    📍 <b>City:</b> {city}
    </div>
    """, unsafe_allow_html=True)

close_ui()