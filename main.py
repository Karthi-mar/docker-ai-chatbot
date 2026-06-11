from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "AI Chatbot API is running"}

@app.post("/chat")
def chat(request: ChatRequest):

    response = requests.post(
        "http://ollama:11434/api/generate",
        json={
            "model": "tinyllama",
            "prompt": request.message,
            "stream": False
        }
    )

    data = response.json()

    return {
        "response": data["response"]
    }