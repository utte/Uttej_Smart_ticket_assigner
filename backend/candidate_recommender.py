from collections import Counter

from backend.historical_search import (
    load_historical_data,
    generate_historical_embeddings,
    search_similar_tickets
)

if __name__ == "__main__":

    historical_df, ticket_texts = (
        load_historical_data()
    )

    historical_embeddings = (
        generate_historical_embeddings(
            ticket_texts
        )
    )

    query = """
    Need VIT creation for SCA findings from Black Duck scan.
    """

    results = search_similar_tickets(
        query,
        historical_df,
        historical_embeddings,
        top_k=20
    )

    counter = Counter()

    for result in results:
        counter[result["assignee"]] += 1

    print("\nCandidate Ranking:\n")

    for engineer, count in counter.most_common():
        print(
            f"{engineer}: {count}"
        )