# 🛡️ SENTINEL AI

### AI-Powered LLM Security Prototype

SENTINEL AI is a cybersecurity prototype developed during the **HEAT Hackathon** by **Team Git Happens**. It demonstrates how Large Language Model (LLM) applications can be protected against prompt-based attacks using semantic threat analysis, session-level behavioral monitoring, and deception-based defense mechanisms.

Rather than simply blocking malicious prompts, SENTINEL AI analyzes user inputs, assigns risk scores, tracks attack behavior across a session, sanitizes sensitive information, and redirects malicious users to a Shadow AI that returns convincing decoy responses.

---

## 🚀 Features

### 🔍 Semantic Threat Analysis

Analyzes prompts for common LLM attacks including:

- Prompt Injection
- Jailbreak Attempts
- Data Extraction Attempts
- PII Probing
- Safe Prompt Classification

---

### 🧠 Behavioral Analysis

Monitors user behavior during a session by:

- Maintaining a dynamic trust score
- Detecting repeated malicious attempts
- Identifying gradual ("low-and-slow") attack patterns
- Updating session threat levels

---

### 🛡️ Shadow AI Deception

Instead of exposing security mechanisms to attackers, the application can redirect blocked requests to a Shadow AI that returns fabricated responses designed to prevent disclosure of genuine system information.

---

### 📊 Interactive Dashboard

The Streamlit dashboard provides:

- System Trust Score
- Session Threat Level
- Risk Score
- Security Grade
- Prompt Statistics
- Attack Log
- Shadow AI Activation Count

---

## ⚙️ Tech Stack

### Frontend

- Streamlit

### Backend

- Python

### AI Integration

- Groq API
- Llama 3.3 70B Versatile

### Libraries

- Streamlit
- python-dotenv
- JSON

---

## 📂 Project Structure

```
sentinel-ai/

├── app.py          # Streamlit application
├── brain.py        # Behavioral analysis logic
├── security.py     # LLM threat detection & Shadow AI
├── README.md
└── __pycache__/
```

---

## 🏗️ Workflow

```
User Prompt
      │
      ▼
Semantic Threat Analysis
      │
      ▼
Risk Classification
      │
      ▼
Behavioral Analysis
      │
      ▼
──────────────
Safe Prompt?
──────────────
      │
 ┌────┴─────┐
 │          │
 ▼          ▼
Allow    Block Prompt
             │
             ▼
        Shadow AI
             │
             ▼
      Decoy Response
```

---

## 💡 Key Capabilities

- AI-assisted threat classification
- Prompt risk scoring
- Security grading
- Session-based behavioral analysis
- Dynamic trust score calculation
- PII detection and sanitization
- Shadow AI deception responses
- Interactive security monitoring dashboard

---

## 🎯 Project Objective

The goal of SENTINEL AI is to demonstrate defensive techniques for securing LLM-powered applications against prompt-based attacks. The prototype combines semantic analysis with behavioral monitoring and deception-based responses to illustrate multiple layers of protection within an interactive application.

---

## 👥 Team

**HEAT Hackathon**

**Team Git Happens**

- Nashra Khan
- Syna Shah
- Nehal Thakur
- Mrunmayee Mhatre
- Krishty Patel

---

## 📄 License

This project was developed for educational and hackathon purposes.

---

⭐ If you found this project interesting, consider giving it a star!
