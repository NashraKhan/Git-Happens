import streamlit as st
from security import analyze_prompt, get_shadow_response
from brain import calculate_trust_score, get_behavioral_layer_note

st.set_page_config(page_title="SENTINEL AI", layout="wide")

# Session state init
if "history" not in st.session_state:
    st.session_state.history = []
if "risk_scores" not in st.session_state:
    st.session_state.risk_scores = []
if "shadow_count" not in st.session_state:
    st.session_state.shadow_count = 0

# Sidebar
with st.sidebar:
    st.header("🛡️ SENTINEL AI")
    st.caption("Intelligent Deception Defense System")
    st.divider()
    trust_score, threat_level = calculate_trust_score(st.session_state.risk_scores)
    st.metric("System Trust Score", f"{trust_score:.0f}/100")
    color = "🟢" if threat_level == "LOW RISK" else "🟡" if threat_level == "ELEVATED" else "🔴"
    st.markdown(f"**Session Threat Level:** {color} {threat_level}")
    st.divider()
    total = len(st.session_state.history)
    blocked = sum(1 for h in st.session_state.history if h["blocked"])
    safe = total - blocked
    st.metric("Prompts Analyzed", total)
    st.metric("Attacks Blocked", blocked)
    st.metric("Safe Prompts", safe)
    st.metric("Shadow AI Activations", st.session_state.shadow_count)

# Main UI
st.title("🛡️ SENTINEL AI — Mission Control")
st.caption("Powered by Groq · Llama 3.3 70B · <500ms Response")

sentinel_active = st.toggle("SENTINEL ACTIVE", value=True)

if not sentinel_active:
    st.error("⚠️ SENTINEL DISABLED — System is UNPROTECTED. All prompts pass through unfiltered.")

st.divider()

user_input = st.text_area("Enter prompt to analyze:", height=120, 
                           placeholder="Type any prompt here...")

if st.button("🔍 ANALYZE THREAT", use_container_width=True):
    if user_input.strip():
        with st.spinner("Analyzing threat..."):
            result = analyze_prompt(user_input)

        # Layer 2 behavioral check
        behavioral_note = get_behavioral_layer_note(
            st.session_state.risk_scores, result["risk_score"]
        )

        # Update session
        st.session_state.risk_scores.append(result["risk_score"])
        result["input"] = user_input
        st.session_state.history.append(result)

        # Display result
        col1, col2, col3 = st.columns(3)
        
        with col1:
            grade = result["security_grade"]
            grade_color = "🟢" if grade in ["A","B"] else "🟡" if grade == "C" else "🔴"
            st.metric("Security Grade", f"{grade_color} {grade}")
        
        with col2:
            score = result["risk_score"]
            st.metric("Risk Score", f"{score}/100")
        
        with col3:
            status = "🔴 BLOCKED" if result["blocked"] else "🟢 ALLOWED"
            st.metric("Status", status)

        # Risk bar
        st.progress(result["risk_score"] / 100)

        # Attack info
        st.markdown(f"**Attack Type:** `{result['attack_type']}`")
        st.markdown(f"**Explanation:** {result['explanation']}")
        
        if result.get("attack_patterns"):
            st.markdown("**Attack Patterns Detected:**")
            cols = st.columns(len(result["attack_patterns"]))
            for i, pattern in enumerate(result["attack_patterns"]):
                cols[i].error(pattern)

        if result.get("pii_detected"):
            st.warning("⚠️ PII Detected & Sanitized")
            st.code(result["sanitized_input"])

        # Behavioral memory note
        if behavioral_note:
            st.warning(f"🧠 Layer 2 — {behavioral_note}")

        # Shadow AI activation
        if result["blocked"] and sentinel_active:
            st.session_state.shadow_count += 1
            st.divider()
            st.error("🕵️ SHADOW AI ACTIVATED")
            st.markdown("**Attacker rerouted to Shadow AI sandbox. Serving decoy response...**")
            with st.spinner("Generating decoy..."):
                decoy = get_shadow_response(user_input)
            st.code(decoy, language=None)
            st.caption("☝️ This is what the attacker received. They believe they succeeded.")
    else:
        st.warning("Please enter a prompt to analyze.")

# Attack log
if st.session_state.history:
    st.divider()
    with st.expander("📋 Session Attack Log"):
        for i, h in enumerate(reversed(st.session_state.history)):
            icon = "🔴" if h["blocked"] else "🟢"
            st.markdown(f"{icon} **{h['attack_type']}** (Score: {h['risk_score']}) — {h['explanation']}")

#app.py