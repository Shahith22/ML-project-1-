import streamlit as st
import requests

st.title("Smart Health Monitoring System")

heart_rate = st.slider("Heart Rate (BPM)", 50, 150, 80)
spo2 = st.slider("SpO2 (%)", 80, 100, 97)
activity = st.selectbox("Activity Level", [0, 1, 2, 3])

if st.button("Predict Health Risk"):
    response = requests.post(
        "http://127.0.0.1:5000/predict",
        json={
            "heart_rate": heart_rate,
            "spo2": spo2,
            "activity": activity
        }
    )

    result = response.json()

    if result["risk_level"] == "Normal":
        st.success("Risk Level: NORMAL")
    elif result["risk_level"] == "Warning":
        st.warning("Risk Level: WARNING")
    else:
        st.error("Risk Level: CRITICAL")
