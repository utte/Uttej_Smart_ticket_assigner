# from backend.historical_search import (
#     load_historical_data,
#     generate_historical_embeddings
# )

# print("Loading historical tickets...")

# historical_df, ticket_texts = (
#     load_historical_data()
# )

# print("Generating embeddings...")

# historical_embeddings = (
#     generate_historical_embeddings(
#         ticket_texts
#     )
# )

# print("Embeddings ready.")

from backend.candidate_recommender import (
    load_historical_data,
    generate_historical_embeddings
)

print("Loading historical tickets...")

historical_df, ticket_texts = (
    load_historical_data()
)

print("Generating embeddings...")

historical_embeddings = (
    generate_historical_embeddings(
        ticket_texts
    )
)

print("Embeddings ready.")