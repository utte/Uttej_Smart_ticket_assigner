# test_llm.py

import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": "i need acab approval",
        "stream": False
    }
)

print(response.json()["response"])