from fastapi import FastAPI
from services.llm import ask_llm

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Debt Agent Running"}

@app.get("/chat")
def chat(q: str):
    return {"response": ask_llm(q)}