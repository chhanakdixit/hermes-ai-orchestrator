from services.llm import ask_llm

def is_valid_query(text):
    keywords = ["debt", "payment", "loan", "due"]

    if any(k in text.lower() for k in keywords):
        return True

    prompt = f"Is this about debt? Answer YES or NO: {text}"
    response = ask_llm(prompt)

    return "yes" in response.lower()