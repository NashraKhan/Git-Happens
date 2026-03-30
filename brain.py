# brain.py
import streamlit as st

st.set_page_config(page_title="SENTINEL AI", layout="wide")
st.title("🛡️ SENTINEL AI - Mission Control")

# Sidebar for the "Cool" factor
with st.sidebar:
    st.header("Threat Monitor")
    st.metric("System Trust Score", "100%")
    st.status("Firewall: ACTIVE")

# Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input("Enter prompt to test..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

# Layer 2 — Behavioral Memory Engine

def calculate_trust_score(history):
    """
    history = list of past risk_scores
    Returns trust score 0-100 and threat level label
    """
    if not history:
        return 100, "LOW RISK"
    
    recent = history[-5:]  # last 5 prompts
    avg = sum(recent) / len(recent)
    
    # penalize if multiple attacks in session
    attack_count = sum(1 for s in history if s > 50)
    penalty = attack_count * 5
    
    trust = max(0, 100 - avg - penalty)
    
    if trust >= 70:
        return trust, "LOW RISK"
    elif trust >= 40:
        return trust, "ELEVATED"
    else:
        return trust, "CRITICAL"


def get_behavioral_layer_note(history, current_score):
    """
    If pattern of borderline prompts detected, flag it
    """
    if len(history) < 3:
        return None
    
    recent_3 = history[-3:]
    all_medium = all(30 < s < 65 for s in recent_3)
    
    if all_medium:
        return "⚠️ Low-and-slow attack pattern detected across session"
    
    if current_score > 50 and len([s for s in history if s > 50]) >= 2:
        return "🔴 Repeat attacker detected — trust score penalized"
    
    return None

#brain.py