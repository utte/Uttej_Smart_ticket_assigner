from sentence_transformers import SentenceTransformer
from sentence_transformers import util

MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)

ticket_1 = """
Need VIT creation for SCA findings identified during Black Duck scan.
Application APP123.
Critical dependency vulnerabilities detected.
"""

ticket_2 = """
Create vulnerability tickets for dependency scan findings from Black Duck.
Application APP456.
Multiple critical and high findings require tracking.
"""

ticket_3 = """
Unable to trigger DAST scan through SecAPI.
Need onboarding support for new application.
"""

embedding_1 = model.encode(ticket_1)
embedding_2 = model.encode(ticket_2)
embedding_3 = model.encode(ticket_3)

score_12 = util.cos_sim(embedding_1, embedding_2)
score_13 = util.cos_sim(embedding_1, embedding_3)

print(f"Ticket1 vs Ticket2: {score_12.item():.4f}")
print(f"Ticket1 vs Ticket3: {score_13.item():.4f}")