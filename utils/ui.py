import streamlit as st

def apply_ui():
    st.markdown("""
    <style>

    /* 🌌 ULTRA BACKGROUND */
    .stApp {
        background: linear-gradient(270deg, #020617, #0f172a, #1e293b);
        background-size: 600% 600%;
        animation: gradientBG 12s ease infinite;
        color: white;
    }

    @keyframes gradientBG {
        0% {background-position:0% 50%;}
        50% {background-position:100% 50%;}
        100% {background-position:0% 50%;}
    }

    /* 🎓 MOVING HEADER */
    .header-container {
        overflow: hidden;
        white-space: nowrap;
        border-bottom: 2px solid #00ffcc;
        padding: 10px;
    }

    .header-text {
        display: inline-block;
        font-size: 26px;
        font-weight: bold;
        color: #00ffcc;
        animation: moveHeader 10s linear infinite;
        text-shadow: 0 0 15px #00ffcc, 0 0 25px #00ffaa;
    }

    @keyframes moveHeader {
        0% { transform: translateX(100%); }
        100% { transform: translateX(-100%); }
    }

    /* 🧊 GLASS CARD */
    .card {
        background: rgba(255,255,255,0.07);
        padding: 20px;
        border-radius: 18px;
        backdrop-filter: blur(15px);
        box-shadow: 0 0 30px rgba(0,255,200,0.2);
        transition: 0.3s;
        margin-top: 10px;
    }

    .card:hover {
        transform: scale(1.02);
        box-shadow: 0 0 40px #00ffcc;
    }

    /* 🚀 SIDEBAR NEON BUTTONS */
    section[data-testid="stSidebar"] div[role="radiogroup"] label {
        background: rgba(255,255,255,0.05);
        padding: 12px;
        margin: 6px 0;
        border-radius: 12px;
        border: 1px solid #00ffcc;
        transition: 0.3s;
        cursor: pointer;
    }

    section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
        box-shadow: 0 0 20px #00ffcc;
        transform: scale(1.05);
    }

    section[data-testid="stSidebar"] input:checked + div {
        box-shadow: 0 0 25px #00ffcc;
        border: 1px solid #00ffcc;
    }

    /* 🎵 FLOATING MUSIC PLAYER */
    .music-player {
        position: fixed;
        bottom: 70px;
        right: 20px;
        width: 220px;
        background: rgba(0,0,0,0.6);
        border-radius: 15px;
        padding: 10px;
        border: 1px solid #00ffcc;
        box-shadow: 0 0 20px #00ffcc;
    }

    /* 🔻 FOOTER */
    .footer {
        position: fixed;
        bottom: 0;
        width: 100%;
        text-align: center;
        padding: 8px;
        background: rgba(0,0,0,0.6);
        color: #00ffcc;
        border-top: 1px solid #00ffcc;
        text-shadow: 0 0 10px #00ffcc;
    }

    </style>
    """, unsafe_allow_html=True)

    # HEADER
    st.markdown("""
    <div class="header-container">
        <div class="header-text">
        🎓 Technocrats Institute of Technology Bhopal | Smart Agriculture AI 🚀
        </div>
    </div>
    """, unsafe_allow_html=True)

    # CARD START
    st.markdown('<div class="card">', unsafe_allow_html=True)


def close_ui():
    st.markdown('</div>', unsafe_allow_html=True)

    # FOOTER
    st.markdown("""
    <div class="footer">
    ✨ Built by Ritesh | AI + Data Science | Hackathon Project ✨
    </div>
    """, unsafe_allow_html=True)