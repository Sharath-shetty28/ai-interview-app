def question_prompt(topic, difficulty):
    prompt = f"""
    Generate exactly 5 {difficulty} level interview questions on {topic}.
    Return each question on a new line.
    No explanations.
    """
    return prompt