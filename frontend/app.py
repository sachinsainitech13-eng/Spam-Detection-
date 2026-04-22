import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(page_title="Spam Detector", page_icon="📩")

st.title("📩 AI Spam Detection System")
st.write("Check whether a message is Spam or Not Spam instantly.")

# Input box
msg = st.text_area("✉️ Enter your message here:")

# Button
if st.button("🔍 Check Message"):
    if msg.strip():
        with st.spinner("Analyzing..."):
            res = requests.post(API_URL, json={"text": msg})
            result = res.json()

        if result["prediction"] == "Spam":
            st.error(f"🚨 Spam Detected ({result['confidence']:.2f})")
        else:
            st.success(f"✅ Safe Message ({result['confidence']:.2f})")
    else:
        st.warning("Please enter a message")