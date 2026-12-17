import streamlit as st
import joblib

model = joblib.load("weather_model.pkl")

st.title("🌦️ Weather Prediction")

temp = st.slider("Temperature (°C)", 10.0, 40.0, 25.0)
humidity = st.slider("Humidity (%)", 20.0, 100.0, 60.0)
pressure = st.slider("Pressure (hPa)", 990.0, 1030.0, 1010.0)
wind = st.slider("Wind speed (km/h)", 0.0, 30.0, 10.0)

if st.button("Predict"):
    prob = model.predict_proba([[temp, humidity, pressure, wind]])[0][1]
    if prob >= 0.5:
        st.error(f"🌧️ Rain expected (chance: {prob*100:.1f}%)")
    else:
        st.success(f"☀️ No rain expected (rain chance: {prob*100:.1f}%)")
