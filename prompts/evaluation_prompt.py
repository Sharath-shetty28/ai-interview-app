def get_evaluation_prompt(topic, difficulty, selected_question, user_answer):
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
     return eval_prompt