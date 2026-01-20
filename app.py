# import streamlit as st
# from groq import Groq
# from dotenv import load_dotenv
# import os

# load_dotenv()
# # Set your Groq API Key
# client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# st.set_page_config(page_title="AI Interview Trainer", layout="centered")

# st.title("🤖 AI Interview Question Generator")
# st.write("Prepare smarter for interviews with AI-powered questions and feedback")

# topic = st.selectbox(
#     "Select Topic",
#     ["DSA", "Python", "OOPs", "DBMS", "Operating Systems", "Computer Networks"]
# )

# difficulty = st.selectbox(
#     "Select Difficulty",
#     ["Easy", "Medium", "Hard"]
# )

# if st.button("Generate Questions"):
#     prompt = f"""
#     Generate 5 {difficulty} level interview questions on {topic}.
#     Only list questions. No explanations.
#     """

#     response = client.chat.completions.create(
#         model="llama-3.1-8b-instant",
#         messages=[{"role": "user", "content": prompt}]
#     )

#     questions = response.choices[0].message.content
#     st.session_state["questions"] = questions

# if "questions" in st.session_state:
#     st.subheader("📌 Interview Questions")
#     st.write(st.session_state["questions"])

#     st.subheader("✍️ Answer One Question")
#     user_answer = st.text_area("Write your answer here")

#     if st.button("Evaluate Answer"):
#         with st.spinner("Evaluating your answer..."):
#             eval_prompt = f"""
#                 You are a strict senior technical interviewer.

#                 Interview Context:
#                 - Topic: {topic}
#                 - Difficulty: {difficulty}

#                 Candidate Answer (evaluate ONLY this text):
#                 {user_answer}

#                 STRICT EVALUATION RULES:
#                 - Do NOT assume what the candidate "meant".
#                 - Do NOT add missing explanations on their behalf.
#                 - Evaluate ONLY what is explicitly written.
#                 - If an important concept is missing, penalize the score.
#                 - Be unbiased and interview-realistic.

#                 Scoring Guidelines:
#                 - 9–10: Complete, correct, well-structured, clear explanation
#                 - 6–8: Mostly correct, but missing depth or minor mistakes
#                 - 3–5: Partial understanding, major gaps
#                 - 0–2: Incorrect or irrelevant answer

#                 Provide output EXACTLY in this format:

#                 Score: X/10

#                 Strengths:
#                 - Bullet points 

#                 Weaknesses:
#                 - Bullet points (Top 3)

                                
#                 Ideal Answer (concise but correct):
#                 - Well-structured explanation with clear logic example
                
#                 Keep the tone professional and constructive.
#                 """



#         eval_response = client.chat.completions.create(
#             model="llama-3.1-8b-instant",
#             messages=[{"role": "user", "content": eval_prompt}]
#         )

#         st.subheader("🧠 AI Feedback")
#         feedback = eval_response.choices[0].message.content
#         st.write(feedback)

# # End of file app.py


import streamlit as st
from groq import Groq
from dotenv import load_dotenv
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
    prompt = f"""
    Generate exactly 5 {difficulty} level interview questions on {topic}.
    Return each question on a new line.
    No explanations.
    """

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

            eval_prompt = f"""
You are a strict senior technical interviewer.

Interview Context:
- Topic: {topic}
- Difficulty: {difficulty}
- Question Asked: {selected_question}

Candidate Answer (evaluate ONLY this text):
{user_answer}

STRICT EVALUATION RULES:
- Do NOT assume intent.
- Do NOT reward answers for concepts not explicitly mentioned.
- Penalize missing logic, incorrect terminology, or vague explanations.
- Judge exactly as a real interview.

Scoring Guidelines:
- 9–10: Fully correct, structured, accurate
- 6–8: Mostly correct, missing depth or clarity
- 3–5: Partial understanding, major gaps
- 0–2: Incorrect or irrelevant

Provide output EXACTLY in this format:

Score: X/10

Strengths:
- Bullet points (only if any)

Weaknesses:
- Bullet points (top 3)

Ideal Answer:
- Concise and technically correct
"""

            eval_response = client.chat.completions.create(
                model=model,
                temperature=temperature,
                messages=[{"role": "user", "content": eval_prompt}]
            )

        st.divider()
        st.subheader("🧠 Interviewer Feedback")
        st.write(eval_response.choices[0].message.content)
