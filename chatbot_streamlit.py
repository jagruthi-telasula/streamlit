import streamlit as st
import numpy as np
import pandas as pd
from datetime import datetime

# ------------------ Page Config ------------------
st.set_page_config(page_title="Chatbot", layout="centered")
# ------------------ Data ------------------
data = pd.DataFrame({
    "question": ["hello", "hi", "courses", "fees", "timing", "bye"],
    "answer": [
        "Hello! How can I help you?",
        "Hi there!",
        "We offer BCA, BBA, MCA.",
        "Fees approx $2000/year.",
        "Open from 9 AM to 5 PM.",
        "Goodbye!"
    ]
})

# ------------------ NLP Logic ------------------
def get_response(user_input):
    user_input = user_input.lower()
    questions = data['question'].values

    scores = []
    for q in questions:
        score = np.sum([word in user_input for word in q.split()])
        scores.append(score)

    best_match = np.argmax(scores)

    if scores[best_match] > 0:
        return data.iloc[best_match]['answer']
    else:
        return "I didn't understand that."

def now():
    return datetime.now().strftime("%H:%M:%S")

# ------------------ UI Title ------------------
st.title("💬 Chatbot (NumPy + Pandas)")

# ------------------ Session State ------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------ Display Chat ------------------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"**🧑 You ({msg['time']}):** {msg['text']}")
    else:
        st.markdown(f"**🤖 Bot ({msg['time']}):** {msg['text']}")

# ------------------ Input ------------------
user_input = st.text_input("Type your message:")

# ------------------ Send Button ------------------
if st.button("Send"):
    if user_input.strip() != "":
        # Save user message
        st.session_state.messages.append({
            "role": "user",
            "text": user_input,
            "time": now()
        })

        # Get bot response
        response = get_response(user_input)

        # Save bot response
        st.session_state.messages.append({
            "role": "bot",
            "text": response,
            "time": now()
        })

        # Refresh UI
        st.rerun()