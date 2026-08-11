import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Weather App", page_icon="⛅", layout="centered")

st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #1e3c72, #2a5298); color: white; }
    h1, h2, h3, p, label { color: white !important; }
    div[data-testid="stMetric"] {
        background-color: rgba(255,255,255,0.1); border-radius: 12px; padding: 15px;
        border: 1px solid rgba(255,255,255,0.2);
    }
    </style>
""", unsafe_allow_html=True)

st.title("⛅ Weather App")
st.write("Enter a city name to view current weather conditions.")

city = st.text_input("Enter city name:", "Chennai")

if st.button("Get Weather") or city:
    # Step 1: Convert city name to coordinates (Geocoding API - free, no key)
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    geo_res = requests.get(geo_url).json()

    if "results" not in geo_res:
        st.error("City not found. Please check the spelling and try again.")
    else:
        lat = geo_res["results"][0]["latitude"]
        lon = geo_res["results"][0]["longitude"]
        city_name = geo_res["results"][0]["name"]
        country = geo_res["results"][0].get("country", "")

        # Step 2: Get weather using coordinates (free, no key)
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather_res = requests.get(weather_url).json()
        current = weather_res["current_weather"]

        temp = current["temperature"]
        windspeed = current["windspeed"]
        weathercode = current["weathercode"]

        st.subheader(f"📍 Weather in {city_name}, {country}")

        col1, col2 = st.columns(2)
        col1.metric("Temperature", f"{temp} °C")
        col2.metric("Wind Speed", f"{windspeed} km/h")

        weather_desc = {
            0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
            45: "Fog", 61: "Light rain", 63: "Moderate rain", 65: "Heavy rain",
            80: "Rain showers", 95: "Thunderstorm"
        }
        condition = weather_desc.get(weathercode, "Unknown")
        st.metric("Condition", condition)