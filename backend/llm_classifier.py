# backend/llm_classifier.py
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL_NAME = "llama3"

def classify_ticket_llm(prompt):


    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "timeout": 60
        }
    )

    return (
        response.json()["response"]
        .strip()
    )