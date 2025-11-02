import streamlit as st
import numpy as np
import joblib

# Page title
st.markdown('<div class="app-card">', unsafe_allow_html=True)
st.markdown("<h2>❤ Heart Risk Predictor</h2>", unsafe_allow_html=True)
st.write("Enter your details and get a quick AI-based risk estimate (for educational purposes).")

# Load model & scaler (ensure heart_model.pkl & scaler.pkl exist in project root)
@st.cache_resource
def load_models():
    model = joblib.load("heart_model.pkl")
    scaler = joblib.load("scaler.pkl")
    return model, scaler

try:
    model, scaler = load_models()
except FileNotFoundError as e:
    st.error("Model or scaler not found. Please place 'heart_model.pkl' and 'scaler.pkl' in the project root.")
    st.stop()

# Input UI
col1, col2 = st.columns(2)
with col1:
    age = st.number_input("Age", min_value=1, max_value=120, value=45)
    sex = st.selectbox("Sex", ["Male", "Female"])
    cp = st.selectbox("Chest Pain Type (cp)", [0, 1, 2, 3])
    trtbps = st.number_input("Resting Blood Pressure (trtbps)", min_value=60, max_value=250, value=120)
    chol = st.number_input("Cholesterol (chol)", min_value=50, max_value=600, value=200)
with col2:
    fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl (fbs)", [0, 1])
    restecg = st.selectbox("Resting ECG Results (restecg)", [0, 1, 2])
    thalachh = st.number_input("Maximum Heart Rate (thalachh)", min_value=40, max_value=250, value=150)
    exng = st.selectbox("Exercise Induced Angina (exng)", [0, 1])
    caa = st.selectbox("Number of Major Vessels (caa)", [0, 1, 2, 3, 4])

st.markdown("---")
if st.button("🔍 Predict"):
    features = np.array([[age,
                          1 if sex == "Male" else 0,
                          cp, trtbps, chol, fbs, restecg, thalachh, exng, caa]])
    scaled = scaler.transform(features)
    pred = model.predict_proba(scaled)[0][1]  # probability of class 1
    percent = int(pred * 100)
    if percent >= 50:
        st.error(f"⚠ Estimated Heart Risk: {percent}% — Consider consulting a cardiologist.")
    else:
        st.success(f"💖 Estimated Heart Risk: {percent}% — Low risk.")

st.markdown("</div>", unsafe_allow_html=True)