import re

POSITIVE_WORDS = {
    "good", "great", "excellent", "awesome", "fantastic", "love", "like", "amazing",
    "happy", "wonderful", "best", "nice", "positive", "pleasant", "enjoy", "beautiful"
}
NEGATIVE_WORDS = {
    "bad", "terrible", "awful", "hate", "dislike", "worse", "worst", "sad",
    "angry", "horrible", "ugly", "negative", "problem", "issue", "disappoint"
}

WORD_RE = re.compile(r"\b[a-zA-Z']+\b")


def sentiment_node(state):
    text = state.get("input", "")
    if not text or not text.strip():
        return {"sentiment": {"label": "NEUTRAL", "score": 0.0}}

    words = [w.lower() for w in WORD_RE.findall(text)]
    if not words:
        return {"sentiment": {"label": "NEUTRAL", "score": 0.0}}

    positive_count = sum(1 for w in words if w in POSITIVE_WORDS)
    negative_count = sum(1 for w in words if w in NEGATIVE_WORDS)

    if positive_count > negative_count:
        label = "POSITIVE"
        score = min(0.95, 0.2 + (positive_count - negative_count) * 0.15)
    elif negative_count > positive_count:
        label = "NEGATIVE"
        score = min(0.95, 0.2 + (negative_count - positive_count) * 0.15)
    else:
        label = "NEUTRAL"
        score = 0.1 if positive_count == negative_count else 0.05

    return {"sentiment": {"label": label, "score": round(score, 2)}}
