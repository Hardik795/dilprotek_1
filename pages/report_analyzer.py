import streamlit as st
import pandas as pd
import io
import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL_NAME = "deepseek/deepseek-r1"

# ---- Page Config ----
st.set_page_config(page_title="📊 Report Analyzer", page_icon="📈")

# ---- Custom CSS ----
st.markdown("""
    <style>
    .report-container {
        background: white;
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.05);
        margin-top: 20px;
    }
    .stButton button {
        background: linear-gradient(90deg, #4CAF50, #2E8B57);
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-size: 16px;
    }
    .stButton button:hover {
        background: linear-gradient(90deg, #45a049, #3cb371);
        transform: scale(1.03);
    }
    </style>
""", unsafe_allow_html=True)

# ---- Header ----
st.markdown("""
    <div style="text-align:center; margin-top: 30px;">
        <h1 style="color:#2E8B57;">📊 Health Report Analyzer</h1>
        <p style="color:#555;">Upload your medical report (CSV/Excel) and let AI generate insights — for educational purposes only.</p>
    </div>
""", unsafe_allow_html=True)

# ---- File Upload ----
uploaded_file = st.file_uploader("Upload Health Report (CSV or Excel)", type=["csv", "xlsx"])

if uploaded_file:
    # Read uploaded file
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.markdown("<div class='report-container'>", unsafe_allow_html=True)
        st.subheader("📄 Report Preview")
        st.dataframe(df)

        # Basic stats
        st.subheader("📈 Basic Statistics")
        st.dataframe(df.describe())

        st.markdown("</div>", unsafe_allow_html=True)

        # ---- AI Insights ----
        if st.button("🧠 Generate AI Insights"):
            st.info("Generating AI insights... please wait ⏳")

            prompt = f"""
            You are a medical data assistant. Analyze this patient's report:
            {df.head(10).to_string()}
            Give a clear, easy-to-understand summary about potential health concerns or positives
            based on this data. Avoid any diagnosis or prescription.
            """

            headers = {
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            }

            data = {
                "model": MODEL_NAME,
                "messages": [
                    {"role": "system", "content": "You are a helpful medical data assistant."},
                    {"role": "user", "content": prompt},
                ],
                "max_tokens": 500,
                "temperature": 0.5
            }

            try:
                r = requests.post(OPENROUTER_URL, headers=headers, json=data, timeout=60)
                r.raise_for_status()
                result = r.json()
                ai_response = result["choices"][0]["message"]["content"]

                st.markdown("""
                <div class='report-container'>
                    <h3>🧠 AI Insights</h3>
                </div>
                """, unsafe_allow_html=True)
                st.success(ai_response)

            except Exception as e:
                st.error(f"Error fetching AI insights: {e}")

    except Exception as e:
        st.error(f"Error reading file: {e}")