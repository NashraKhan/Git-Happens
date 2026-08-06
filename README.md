# 🛡️ SENTINEL AI

> Intelligent Deception Defense System for Large Language Models (LLMs)

SENTINEL AI is an AI-powered cybersecurity application developed during the **HEAT Hackathon** by Team **Git Happens**.

The system protects LLM-based applications against prompt injection, jailbreak attempts, sensitive data extraction, and PII-related attacks by combining semantic analysis, behavioral memory, and deception-based defense.

Instead of simply blocking attackers, SENTINEL AI can redirect malicious users to a **Shadow AI sandbox**, serving convincing decoy responses while protecting the real system.

---

## ✨ Features

### 🛡️ Layer 1 — Semantic Threat Detection

Detects malicious prompts including:

- Prompt Injection
- Jailbreak Attempts
- System Prompt Extraction
- Sensitive Data Extraction
- PII Detection & Sanitization

---

### 🧠 Layer 2 — Behavioral Memory Engine

Tracks user behavior throughout a session to identify:

- Repeat attackers
- Gradually escalating ("low-and-slow") attacks
- Trust score degradation
- Dynamic threat level assessment

---

### 🕵️ Layer 3 — Shadow AI Deception

Instead of exposing security mechanisms:

- Attackers are silently redirected
- Fake credentials are generated
- Fake system prompts are returned
- Decoy API keys are fabricated
- Attackers believe they succeeded while real data remains protected

---

### 📊 Interactive Security Dashboard

The application provides a live dashboard displaying:

- System Trust Score
- Session Threat Level
- Risk Score
- Security Grade
- Prompt Statistics
- Blocked Attacks
- Shadow AI Activations
- Session Attack Log

---

## ⚙️ Tech Stack

### Frontend

- Streamlit

### Backend

- Python

### AI Model

- Groq API
- Llama 3.3 70B Versatile

### Additional Libraries

- python-dotenv
- JSON
- Streamlit Session State

---

## 🏗️ System Architecture

```
User Prompt
      │
      ▼
Layer 1
Semantic Threat Analysis
      │
      ▼
Risk Classification
      │
      ▼
Layer 2
Behavioral Memory Engine
      │
      ▼
Trust Score Calculation
      │
      ▼
───────────────
Safe Prompt?
───────────────
      │
 ┌────┴────┐
 │         │
Yes       No
 │         │
 ▼         ▼
Allow   Shadow AI
            │
            ▼
Decoy Response
```

---

## 🚀 Key Capabilities

- AI-powered prompt classification
- Risk scoring (0–100)
- Security grading (A–F)
- Session-based behavioral analysis
- Trust score calculation
- PII sanitization
- Shadow AI deception
- Interactive Streamlit dashboard
- Real-time attack monitoring

---

## 📂 Project Structure

```
Git-Happens/

├── app.py
├── brain.py
├── security.py
├── README.md
└── __pycache__/
```

---

## 🎯 Hackathon Objective

The project explores modern defensive techniques for securing Large Language Models against prompt-based attacks. Rather than relying solely on blocking malicious requests, SENTINEL AI introduces a deception-based approach that misleads attackers through realistic but fabricated responses while preserving the integrity of the protected system.

---

## 👥 Team

**Team Git Happens**

- Nashra Khan
- Krishty

---

⭐ Built during the HEAT Hackathon.
