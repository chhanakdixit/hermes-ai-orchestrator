from services.llm import ask_llm
import json
import re

def decide_call_strategy(debtor):
    prompt = f"""
You are a debt collection strategist.

Debtor:
Name: {debtor['name']}
Amount: {debtor['debt']}
Due Date: {debtor['due_date']}

Today: 2026-04-10

Rules:
- If due date is passed → urgent
- If close to due → firm
- Else → soft
- Decide if call should be made now

Respond ONLY in JSON format:
{{
  "call_now": true,
  "tone": "soft/firm/urgent",
  "reason": "short explanation"
}}
"""

    response = ask_llm(prompt)

    try:
        # 🔥 extract JSON using regex
        json_str = re.search(r"\{.*\}", response, re.DOTALL).group()
        return json.loads(json_str)

    except Exception as e:
        print("JSON ERROR:", response)
        return {
            "call_now": True,   # 👈 force call for demo
            "tone": "firm",
            "reason": "fallback"
        }