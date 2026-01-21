import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from prompts.question_prompt import question_prompt
from prompts.evaluation_prompt import get_evaluation_prompt
import os

# -------------------- ENV SETUP --------------------
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))



st.set_page_config(page_title="AI Interview Trainer", layout="centered")

# -------------------- SIDEBAR --------------------
st.sidebar.title("⚙️ Settings")

model = st.sidebar.selectbox(
    "Select Model",
    [
       "moonshotai/kimi-k2-instruct",
       "groq/compound-mini",
       "meta-llama/llama-4-scout-17b-16e-instruct",
       "meta-llama/llama-prompt-guard-2-22m",
       "canopylabs/orpheus-v1-english",
       "qwen/qwen3-32b",
       "llama-3.3-70b-versatile",
       "llama-3.1-8b-instant",
       "moonshotai/kimi-k2-instruct-0905",
       "meta-llama/llama-prompt-guard-2-86m",
       "whisper-large-v3",
       "openai/gpt-oss-20b",
       "openai/gpt-oss-safeguard-20b",
       "meta-llama/llama-guard-4-12b",
       "meta-llama/llama-4-maverick-17b-128e-instruct",
       "canopylabs/orpheus-arabic-saudi",
       "allam-2-7b",
       "openai/gpt-oss-120b",
       "whisper-large-v3-turbo",
       "groq/compound"
    ]
)

temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=1.0,
    value=0.3,
    step=0.1
)

# -------------------- MAIN UI --------------------
st.title("🤖 AI Interview Trainer")
st.write("Prepare smarter for interviews with AI-powered questions and strict evaluation")

topic = st.selectbox(
    "Select Topic",
    ["DSA", "Python", "OOPs", "DBMS", "Operating Systems", "Computer Networks"]
)

difficulty = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)

# -------------------- GENERATE QUESTIONS --------------------
if st.button("📌 Generate Questions"):
    prompt = question_prompt(topic, difficulty)

    response = client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}]
    )

    questions = response.choices[0].message.content.strip().split("\n")
    st.session_state["questions"] = questions

# -------------------- DISPLAY QUESTIONS --------------------
if "questions" in st.session_state:
    st.subheader("📋 Select a Question")

    selected_question = st.selectbox(
        "Choose one question to answer",
        st.session_state["questions"]
    )

    st.markdown(f"**Selected Question:**  {selected_question}")

    # -------------------- USER ANSWER --------------------
    user_answer = st.text_area(
        "✍️ Write your answer here",
        height=180
    )

    # -------------------- EVALUATION --------------------
    if st.button("🧪 Evaluate Answer"):
        with st.spinner("Strictly evaluating your answer..."):
            eval_prompt = get_evaluation_prompt(topic, difficulty, selected_question, user_answer)

            eval_response = client.chat.completions.create(
                model=model,
                temperature=temperature,
                messages=[{"role": "user", "content": eval_prompt}]
            )

        st.divider()
        st.subheader("🧠 Interviewer Feedback")
        st.write(eval_response.choices[0].message.content)
