
import streamlit as st
import joblib
import re
import numpy as np
from pathlib import Path

st.set_page_config(
    page_title="Scam Alert for Seniors",
    page_icon="🛡️",
    layout="centered"
)

@st.cache_resource
def load_model():
    return joblib.load(
        Path(__file__).parent / "scam_model.pkl"
    )

model = load_model()

def clean_message(message):
    message = str(message).lower()
    message = re.sub(r'http\S+|www\.\S+|\[link\]', ' LINKTOKEN ', message)
    message = re.sub(r'\b\d{10}\b', ' PHONETOKEN ', message)
    message = re.sub(r'(rs\.?|inr|₹)\s?\d+([,.]\d+)?', ' MONEYTOKEN ', message)
    message = re.sub(r'\b\d{4,8}\b', ' CODETOKEN ', message)
    return message

def warning_sound():
    rate = 44100
    t = np.linspace(0, 0.4, int(rate * 0.4))
    beep = 0.4 * np.sin(2 * np.pi * 880 * t)
    silence = np.zeros(int(rate * 0.2))
    sound = np.tile(
        np.concatenate([beep, silence]), 3
    )
    st.audio(sound, sample_rate=rate, autoplay=True)

st.markdown("""
<style>
.stApp {
    background-color: #F0F7F5;
    color: #153D35;
}
h1, h2, h3 {
    color: #153D35 !important;
}
.stButton > button {
    background-color: #176B57;
    color: white;
    border-radius: 12px;
    font-size: 20px;
    font-weight: bold;
    min-height: 50px;
    width: 100%;
}
textarea {
    font-size: 22px !important;
    background-color: #FFFFFF !important;
    color: #153D35 !important;
    border: 2px solid #176B57 !important;
    border-radius: 12px !important;
}

textarea::placeholder {
    color: #64748B !important;
}

[data-testid="stWidgetLabel"] p {
    color: #153D35 !important;
    font-size: 18px !important;
    font-weight: bold !important;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ Scam Alert for Seniors")
st.subheader("SMS Safety Assistant")

st.write("Check whether a message may be a scam.")

st.markdown("### നിങ്ങളുടെ SMS ഇവിടെ നൽകുക")

def clear_message():
    st.session_state.sms = ""

message = st.text_area(
    "Enter or paste your SMS",
    height=180,
    key="sms",
    placeholder="Paste your message here..."
)

col1, col2 = st.columns([2, 1])

with col1:
    check = st.button(
        "🔍 Check Message",
        use_container_width=True
    )

with col2:
    st.button(
        "Clear",
        on_click=clear_message,
        use_container_width=True
    )

if check:
    if not message.strip():
        st.warning("Please enter a message.")

    else:
        cleaned = clean_message(message)
        probability = model.predict_proba([cleaned])[0]
        spam_index = list(model.classes_).index("spam")
        spam_score = probability[spam_index]

        if spam_score >= 0.3:
            st.markdown("""
            <div style="background:#FDE8E7;
            color:#B91C1C;padding:25px;
            border-radius:15px;font-size:26px;
            font-weight:bold;line-height:1.9;">

            ⚠️ തട്ടിപ്പ് SMS ആകാം!<br>
            ഈ ലിങ്കിൽ ക്ലിക്ക് ചെയ്യരുത്.<br>
            OTP, PIN ആരോടും പറയരുത്.<br>
            വീട്ടിലുള്ള ഒരാളോട് ചോദിച്ച് ഉറപ്പാക്കുക.

            </div>
            """, unsafe_allow_html=True)

            st.write("🔊 Warning Sound")
            warning_sound()

        else:
            st.markdown("""
            <div style="background:#E7F5E9;
            color:#166534;padding:25px;
            border-radius:15px;font-size:26px;
            font-weight:bold;line-height:1.9;">

            ✅ ഇത് സാധാരണ SMS ആയിരിക്കാം.<br>
            എങ്കിലും അയച്ച ആളെ ഉറപ്പാക്കുക.

            </div>
            """, unsafe_allow_html=True)

st.divider()

st.caption(
    "AI predictions may not always be correct. "
    "Do not share confidential information."
)

st.markdown("**Design Thinking Mini Project**")
st.markdown("Developed by Fathima T. A. & Jyothika")
