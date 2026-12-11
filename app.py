
import streamlit as st
import pandas as pd
import joblib

# Load trained AI model
model = joblib.load("gas_model.pkl")

st.set_page_config(
    page_title="Industrial Gas Monitoring AI",
    page_icon="🏭",
    layout="centered"
)

st.title("🏭 Industrial Gas Monitoring System")
st.subheader("Edge AI – Harmful Gas Monitoring")

st.info("DEMO MODE: Using manually entered experimental sensor values. ESP32 is not connected.")

st.markdown("### Enter sensor readings")

mq6 = st.number_input("MQ6 Reading", min_value=0, value=337)
mq7 = st.number_input("MQ7 Reading", min_value=0, value=666)
mq135 = st.number_input("MQ135 Reading", min_value=0, value=416)

if st.button("Run AI Prediction"):
    readings = pd.DataFrame({
        "MQ6": [mq6],
        "MQ7": [mq7],
        "MQ135": [mq135]
    })

    prediction = model.predict(readings)[0]

    st.markdown("### AI Prediction")

    if prediction == "Normal_candidate":
        st.success("NORMAL CANDIDATE")
    else:
        st.warning("POTENTIAL RISK CANDIDATE")

    st.write("Model output:", prediction)

    st.markdown("### Sensor Readings")
    st.write(readings)

st.divider()

st.caption(
    "Experimental academic demonstration using a GitHub dataset. "
    "Not connected to live sensors and not certified for industrial safety."
)
