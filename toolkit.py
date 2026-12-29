"""Shared workflows, input checks, and output validation."""
import json
from prompts import build_prompt, json_prompt

LABELS = {"positive", "negative", "neutral"}

def parse_sentiment_json(raw):
    try:
        data = json.loads(raw)
    except (TypeError, ValueError):
        return None
    if (isinstance(data, dict) and set(data) == {"sentiment"}
            and isinstance(data["sentiment"], str)
            and data["sentiment"] in LABELS):
        return data
    return None

def valid_label(raw):
    cleaned = raw.strip().lower().rstrip(".")
    return cleaned if cleaned in LABELS else None

def run_task(task, text, generate):
    """generate(prompt) is injectable; makes offline testing possible."""
    prompt = build_prompt(task, text)
    if task != "classify":
        return {"task": task, "prompt": prompt, "output": generate(prompt)}
    # First request model-generated JSON, then validate strictly.
    raw = generate(json_prompt(text))
    parsed = parse_sentiment_json(raw)
    if parsed is not None:
        return {"task": task, "raw_model_output": raw, "output": parsed,
                "status": "model_json_valid"}
    # If the model cannot produce JSON, request a label and serialize in Python.
    label_raw = generate(prompt)
    label = valid_label(label_raw)
    if label is not None:
        return {"task": task, "raw_model_output": raw, "fallback_output": label_raw,
                "output": {"sentiment": label}, "status": "python_serialized_model_label"}
    return {"task": task, "raw_model_output": raw, "fallback_output": label_raw,
            "output": None, "status": "validation_failed"}
