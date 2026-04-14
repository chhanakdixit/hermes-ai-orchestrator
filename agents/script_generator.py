from services.llm import ask_llm

def generate_script(debtor, tone):
    prompt = f"""
    Create a short debt collection call script.

    Name: {debtor['name']}
    Amount: ₹{debtor['debt']}
    Tone: {tone}

    Max 2 lines.
    """

    return ask_llm(prompt)