import requests
from backend.prompt_builder import build_prompt

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"


def classify_ticket_llm(ticket):

    prompt = build_prompt(ticket)

    print("=" * 50)
    print(prompt)
    print("=" * 50)

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
        }
    )

    answer = response.json()["response"].strip().lower()


    # print("LLM RESPONSE:", answer)

    return answer