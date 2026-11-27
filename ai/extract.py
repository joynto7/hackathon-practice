import json

def extract(message: str) -> dict:
    """Call the LLM and return validated JSON; fall back on failure."""
    try:
        data = json.loads(call_llm(message))
        assert "urgency" in data
        return data
    except Exception:
        return {"urgency": "Needs manual review", "raw": message}

def call_llm(message: str) -> str:  # placeholder for the real API call
    return json.dumps({"urgency": "High", "reason": "demo"})
