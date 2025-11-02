import streamlit as st
import requests
import os
from dotenv import load_dotenv
import json
# Load API key
load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL_NAME = "deepseek/deepseek-r1"



# --------------- GLOBAL THEME (paste near top of app.py) ---------------
st.set_page_config(page_title="HealthBuddy", page_icon="🩺", layout="centered")

  


st.title("🩺 HealthBuddy – AI Health Information Assistant")
st.caption("💡 Powered by DeepSeek R1 (via OpenRouter)\n⚠ For informational purposes only – not a diagnosis.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.chat_input("Type your health-related question...")

def call_deepseek(user_message):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }
    system_prompt = {
        "role": "system",
        "content": (
            "You are HealthBuddy, a friendly and safe medical information assistant. "
            "Provide factual, evidence-based general health guidance, "
            "but never offer a medical diagnosis. Always remind users to consult professionals."
        ),
    }
    data = {
        "model": MODEL_NAME,
        "messages": [
            system_prompt,
            {"role": "user", "content": user_message}
        ],
        "max_tokens": 500,
        "temperature": 0.4
    }

    try:
        r = requests.post(OPENROUTER_URL, headers=headers, json=data, timeout=60)
        r.raise_for_status()
        result = r.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        print("Error:", e)
        return "⚠ Sorry, something went wrong while fetching the response."

# ---- Display Chat ----
chat_container = st.container()

with chat_container:
    for chat in st.session_state.chat_history:
        if chat["role"] == "user":
            st.chat_message("user").markdown(chat["content"])
        else:
            st.chat_message("assistant").markdown(chat["content"])

if user_input:
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.spinner("Thinking..."):
        ai_reply = call_deepseek(user_input)

    st.session_state.chat_history.append({"role": "assistant", "content": ai_reply})
    with st.chat_message("assistant"):
        st.markdown(ai_reply)


    

