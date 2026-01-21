# 🤖 AI Interview Question Generator & Evaluator

## 📌 Overview

The AI Interview Question Generator & Evaluator is an AI-powered application that helps users prepare for technical interviews by generating structured interview questions and evaluating answers with detailed feedback.

This application goes beyond a simple chatbot by providing topic-based question generation, difficulty control, answer evaluation, scoring, and learning-oriented feedback.

---

## 🚀 Features

- Topic-based interview question generation
- Difficulty selection (Easy / Medium / Hard)
- User-selectable Groq LLM models
- Temperature control (0.0 – 1.0) for response creativity
- AI-based answer evaluation
- Score out of 10
- Strengths and improvement suggestions
- Ideal answer comparison
- Designed for interview learning and preparation

---

## 🧠 Intelligence Beyond a Chatbot

- Structured prompt-based question generation
- Separate evaluation logic for answers
- Controlled LLM behavior using model and temperature selection
- Actionable feedback instead of simple responses

---

## 📁 Project Structure

ai-interview-app/
│
├── app.py
│
├── prompts/
│ ├── question_prompt.py
│ └── evaluation_prompt.py
│
├── requirements.txt
├── README.md
└── .env



---

## 🛠 Tech Stack

- Groq API (LLM)
- Streamlit (Frontend)
- Python

---

## ⚙️ How to Run

1. Install dependencies:

```bash
pip install -r requirements.txt
```


2.Set Groq API Key:
```
setx GROQ_API_KEY "your_api_key"
```

3.Run the application:
```

streamlit run app.py

```


🎯 Use Cases

- Technical interview preparation
- DSA and core CS subject learning
- Self-evaluation using AI feedback
- Placement and job interview practice

