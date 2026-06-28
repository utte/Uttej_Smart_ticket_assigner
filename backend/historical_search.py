import pandas as pd
from pathlib import Path

from sentence_transformers import SentenceTransformer
from sentence_transformers import util

from backend.ticket_text_builder import (
    build_ticket_text
)

EMBEDDING_MODEL = "all-MiniLM-L6-v2"

BASE_DIR = Path(__file__).resolve().parent.parent

EXCEL_FILE = (
    BASE_DIR
    / "data"
    / "Ticket_Assignment_Hackathon_Dataset.xlsx"
)


model = SentenceTransformer(
    EMBEDDING_MODEL
)


def load_historical_data():

    historical_df = pd.read_excel(
        EXCEL_FILE,
        sheet_name="Historical_Tickets"
    )

    ticket_texts = []

    for _, row in historical_df.iterrows():

        ticket_texts.append(
            build_ticket_text(row)
        )

    return (
        historical_df,
        ticket_texts
    )


def generate_historical_embeddings(
    ticket_texts
):

    return model.encode(
        ticket_texts,
        show_progress_bar=True
    )


def search_similar_tickets(
    query,
    historical_df,
    historical_embeddings,
    DEFAULT_TOP_K = 20
):

    query_embedding = model.encode(
        query
    )

    scores = util.cos_sim(
        query_embedding,
        historical_embeddings
    )[0]

    top_results = scores.argsort(
        descending=True
    )[:top_k]

    results = []

    for idx in top_results.tolist():

        row = historical_df.iloc[idx]

        results.append({
            "sctask": row["SCTASK Number"],
            "assignee": row["Assigned To"],
            "description": row["Description"],
            "task_type": row["Task Type"],
            "category": row["Category"],
            "service_stream": row["Service Stream"],
            "additional_comments": row["Additional Comments"],
            "similarity": float(scores[idx])
        })

    return results


if __name__ == "__main__":

    historical_df, ticket_texts = (
        load_historical_data()
    )

    historical_embeddings = (
        generate_historical_embeddings(
            ticket_texts
        )
    )

    results = search_similar_tickets(
        """
        Need VIT creation
        for SCA findings.
        """,
        historical_df,
        historical_embeddings
    )

    print(results[:5])