"""Reusable prompt templates. No model dependencies."""

TASKS = {
    "summarize": "Summarizer",
    "email": "Email assistant",
    "resume": "Resume assistant",
    "code": "Coding and debugging assistant",
    "research": "Research planning assistant",
    "classify": "Sentiment classifier (JSON output)",
}

TEMPLATES = {
    "summarize": "Summarize the passage in two concise sentences. Preserve key facts and do not add new claims. Passage: {text}",
    "email": "Act as a professional email assistant. Write a polite short email with a subject and body using only these details. Do not invent commitments. Details: {text}",
    "resume": "Act as a resume reviewer. Rewrite the supplied experience as concise resume bullet points. Do not invent achievements, numbers or skills. Experience: {text}",
    "code": "Act as a Python coding tutor. Explain the likely bug and suggest a corrected code snippet. Do not claim that the code was executed. Problem: {text}",
    "research": "Act as a research planning assistant. Suggest three research questions and useful types of reliable sources. Do not invent citations or claim to have searched online. Topic: {text}",
    "classify": "Classify the sentiment as exactly one word: positive, negative, or neutral. Text: {text}",
}

def build_prompt(task, text):
    if task not in TEMPLATES:
        raise ValueError("Unknown task.")
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Enter non-empty text.")
    return TEMPLATES[task].format(text=text.strip())

def zero_shot(text):
    return f"Classify the sentiment as positive, negative, or neutral: {text}"

def few_shot(text):
    return ("Classify sentiment as positive, negative, or neutral.\n"
            "Text: I loved the class.\nSentiment: positive\n"
            "Text: The app crashed.\nSentiment: negative\n"
            "Text: The meeting is at noon.\nSentiment: neutral\n"
            f"Text: {text}\nSentiment:")

def role_based(text):
    return ("Act as a patient college tutor. Explain in two simple sentences, "
            f"with one example. Topic: {text}")

def json_prompt(text):
    return ('Classify sentiment. Output only a JSON object with key "sentiment" '
            'and a value of "positive", "negative", or "neutral". '
            f'Text: {text}')
