from agents.manager import run_manager
from agents.guardrails import is_valid_query
from services.llm import ask_llm

print("\n🚀 Starting AI Debt Agent...\n")

run_manager()

print("\n💬 Chat mode (type exit):")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        break

    if not is_valid_query(user):
        print("Bot: I can only help with debt or payment related queries.")
        continue

    print("Bot:", ask_llm(user))