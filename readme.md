# 📘 Interview Practice Partner

### *AI-Powered Conversational Mock Interview Agent*

This project is built as part of the **Eightfold.ai – AI Agent Building Assignment**.
The goal is to create an AI agent that conducts realistic mock interviews, adapts to user personas, scores answers, and provides post-interview feedback.

---

## 🚀 Overview

**Interview Practice Partner** is an interactive AI system that simulates a real interviewer.
It supports multiple job roles, adaptive questioning, interviewer personas, follow-up questions, scoring, feedback, and a summary report.

Users can:

* Choose a **role**, **difficulty level**, and **interviewer persona**
* Receive **role-specific interview questions**
* Get **follow-up questions** based on missing information
* Receive **scoring + feedback** for each answer
* View a **final interview report** highlighting strengths and weaknesses

---

## ✅ Features

### 🎯 Role-Based Interviews

Supports 22+ job roles including Frontend Developer, Backend Developer, Sales Executive, Retail Associate, Product Manager, and more.

### 🧠 Persona-Driven Interactions

Interviewer tone adapts based on persona:

* **Efficient** — short and direct
* **Confused** — adds hints & clarifications
* **Chatty** — conversational and friendly
* **Edge-case** — tricky and deep technical questions
* **Stern** — strict, challenging tone

### 🔍 Follow-Up Question Mechanism

If the user's answer misses important points, the agent generates a **follow-up question** to dive deeper.

### 📝 Intelligent Scoring

Each answer is evaluated with:

* Score
* Covered vs missing points
* Feedback
* Improvement suggestions

### 📊 Final Report

A detailed summary showing:

* Average score
* Strengths
* Weaknesses
* Complete Q&A log

---

## 🏗️ System Architecture

```
Frontend (React + Tailwind)
   ↓ REST API
Backend (FastAPI + Groq LLM)
   ↓
SQLite Database (Session Storage)
```

---

## 📂 Folder Structure

```
interview-practice-partner/
│
├── backend/
│   ├── main.py
│   ├── utils/llm.py
│   ├── database/db.py
│   ├── models/session.py
│   ├── prompts/
│   │   ├── interviewer_prompt.txt
│   │   ├── scoring_prompt.txt
│   │   ├── role_templates.json
│   │   └── persona_templates.json
│
└── frontend/
    ├── src/
    │   ├── pages (Home, Interview, Report)
    │   ├── components (ChatWindow, MessageBubble)
    │   └── services/api.js
    └── index.css (Tailwind)
```

---

## ⚙️ Tech Stack

**Frontend:** React, Vite, TailwindCSS
**Backend:** FastAPI, Groq LLM (Llama 3 models), SQLite
**Other:** UUID, JSON prompts, REST API

---

## 🔧 Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone <your_repo_url>
cd interview-practice-partner
```

---

## 🖥 Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

Add `.env` in `backend/`:

```
GROQ_API_KEY=your_key_here
GROQ_MODEL=llama-3.1-8b-instant
```

Run backend:

```bash
uvicorn main:app --reload --port 8000
```

---

## 💻 Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Visit:

```
http://localhost:5173
```

---

## 🧠 How It Works

### 1. User selects role, level, persona

Stored in backend session.

### 2. First question is generated

Using role + persona templates.

### 3. User answers

Backend scores response.

### 4. Follow-up generated if needed

Does NOT count toward main question limit.

### 5. After final question

User sees a detailed **report page**.

---

## 🧩 Design Decisions

* **FastAPI** chosen for async, lightweight server design
* **Groq Llama models** for free, fast inference
* **Tailwind** for clean UI without overhead
* **Role + Persona templates** ensure consistent behavior
* **Strict JSON prompts** to avoid malformed LLM responses
* **SQLite** keeps data storage simple and portable

---

## 🎥 Demo Workflow

1. Select Role (e.g., Frontend Developer)
2. Select Persona (e.g., Chatty)
3. Start interview
4. Answer 3 questions
5. Show follow-up questions
6. Review scoring feedback
7. Finish interview and open Final Report

---

## 🚀 Future Enhancements

* Voice input & output
* Export final report as PDF
* Multi-language interviews
* User progress analytics

---

## 🏁 Conclusion

Interview Practice Partner fulfills the core requirements of the Eightfold AI Agent Building Assignment by demonstrating:

* Realistic conversational flow
* Adaptive agent behavior
* Persona-based tone control
* Follow-up question reasoning
* Scoring & feedback
* Clean and simple UI

You can now paste this README directly in your project repository.
