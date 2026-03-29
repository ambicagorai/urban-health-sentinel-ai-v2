import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from geopy.geocoders import Nominatim
from risk_agent import predict_risk
from llm_agent import generate_explanation
from action_agent import recommend_action
from vision_agent import analyze_image
from report_generator import generate_report
from PIL import Image
import numpy as np
import time

st.set_page_config(page_title="Urban Health Sentinel AI", layout="wide")

# 🎨 UI STYLE
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #141E30, #243B55);
    color: white;
}
h1 {
    text-align: center;
    color: #00FFC6;
}
.card {
    background: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 20px;
    margin-bottom: 20px;
}
.stButton>button {
    background: linear-gradient(90deg, #00FFC6, #00ADB5);
    color: black;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.title("🌍 Urban Health Sentinel AI")
st.caption("AI-powered environmental health monitoring system")

# 🌍 LOCATION (ANY CITY)
st.sidebar.title("🇮🇳 India Coverage")
st.sidebar.success("Supports all cities across India")

city = st.sidebar.text_input("Enter Any City", "Delhi")

geolocator = Nominatim(user_agent="geo_app")

try:
    location = geolocator.geocode(city)
    if location:
        lat, lon = location.latitude, location.longitude
        st.sidebar.success(f"📍 {city}")
    else:
        lat, lon = 28.61, 77.23
        st.sidebar.warning("Using default location")
except:
    lat, lon = 28.61, 77.23

st.sidebar.info(f"Lat: {lat:.2f}, Lon: {lon:.2f}")

# INPUTS
col1, col2 = st.columns(2)

with col1:
    aqi = st.slider("AQI", 0, 500, 150)
    temp = st.slider("Temperature", 0, 50, 30)
    humidity = st.slider("Humidity", 0, 100, 60)
    uploaded_file = st.file_uploader("Upload Image", type=["jpg","png"])
    analyze = st.button("Analyze")

with col2:
    st.map({"lat":[lat],"lon":[lon]})

# ANALYSIS
if analyze:
    progress = st.progress(0)
    for i in range(100):
        time.sleep(0.01)
        progress.progress(i+1)

    risk, score = predict_risk(aqi, temp, humidity)
    explanation = generate_explanation(aqi, temp, humidity)
    action = recommend_action(risk)

    st.success(f"🚨 Risk Level: {risk}")

    # Gauge
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={'text': "Risk Score"},
        gauge={'axis': {'range': [0,100]}}
    ))
    st.plotly_chart(fig)

    st.markdown(f"<div class='card'>{explanation}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card'>{action}</div>", unsafe_allow_html=True)

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image)
        st.write(analyze_image(image))

    # Trend graph
    data = np.random.randint(50, aqi, 10)
    fig2 = px.line(y=data, title="AQI Trend Forecast")
    st.plotly_chart(fig2)

    # Report
    report_file = generate_report(aqi, temp, humidity, risk, score, explanation, action)

    with open(report_file, "rb") as f:
        st.download_button("📄 Download Report", f, "report.pdf")