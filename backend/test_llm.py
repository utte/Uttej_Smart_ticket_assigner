# test_llm.py

import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": "Return only: vit_creation",
        "stream": False
    }
)

print(response.json()["response"])