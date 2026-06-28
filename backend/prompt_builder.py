from typing import List


def build_prompt(user_query: str, similar_tickets: List[dict]):

    prompt = f"""
You are an enterprise DevSecOps Security Operations assistant.

IMPORTANT RULES

- Answer ONLY using the historical tickets below.
- Use ONLY the historical tickets below.

    Do NOT rely on any outside knowledge.

    If the historical tickets do not provide enough evidence,
    return:

    Unknown

    Do not guess.

    Do not infer information not supported by the retrieved tickets.
- If enough evidence is not available, say:
  "Insufficient historical evidence."

Return ONLY JSON.

JSON Format:

{{
    "intent":"",
    "category":"",
    "service_stream":"",
    "recommended_task_type":"",
    "confidence":"",
    "reason":""
}}

===================================================
USER REQUEST
===================================================

{user_query}

===================================================
HISTORICAL TICKETS
===================================================

"""

    for i, ticket in enumerate(similar_tickets, 1):

        prompt += f"""

Ticket {i}

SCTASK:
{ticket['sctask']}

Task Type:
{ticket['task_type']}

Category:
{ticket['category']}

Service Stream:
{ticket['service_stream']}

Assigned Engineer:
{ticket['assignee']}

Description:
{ticket['description']}

Additional Comments:
{ticket['additional_comments']}

Similarity:
{ticket['similarity']:.2f}

--------------------------------------

"""

    return prompt