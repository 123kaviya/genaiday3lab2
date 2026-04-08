def positive_handler(state):
    return {
        "response": f"😊 Positive: {state['input']}"
    }

def neutral_handler(state):
    return {
        "response": f"😐 Neutral: {state['input']}"
    }

def negative_handler(state):
    return {
        "response": f"⚠️ Negative detected. Handling: {state['input']}"
    }

def fallback_handler(state):
    return {
        "response": "❓ Low confidence. Please rephrase."
    }