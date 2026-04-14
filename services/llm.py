import requests
from config import OPENROUTER_API_KEY

def ask_llm(prompt):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "HTTP-Referer": "http://localhost",
        "X-Title": "Debt Agent Project",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        res = requests.post(url, headers=headers, json=data)
        result = res.json()

        if "choices" not in result:
            return "Error from LLM API"

        return result["choices"][0]["message"]["content"]

    except Exception as e:
        return f"LLM error: {str(e)}"