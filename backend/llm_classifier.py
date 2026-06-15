# backend/llm_classifier.py

import requests

def classify_ticket_llm(text):

    prompt = f"""
Classify this cybersecurity ticket.

Allowed categories:

vit_creation
testrun_creation
defect_creation
false_positive
scan_onboarding
other

Return ONLY category name.

Ticket:
{text}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return (
        response.json()["response"]
        .strip()
        .lower()
    )