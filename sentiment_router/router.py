CONF_THRESHOLD = 0.2  # Lower threshold for rule-based sentiment

def route_decision(state):
    sentiment = state.get("sentiment", {})
    label = sentiment.get("label", "")
    score = sentiment.get("score", 0)

    if label == "POSITIVE":
        return "positive"

    if label == "NEGATIVE":
        return "negative"

    if score < CONF_THRESHOLD:
        return "fallback"

    return "neutral"  # Default to neutral