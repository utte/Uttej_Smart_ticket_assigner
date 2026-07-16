from collections import Counter
# from backend.ticket_classifier import classify_ticket
from backend.embedding_cache import (
    historical_df,
     historical_embeddings)

from backend.skills_matcher import (
    get_eligible_engineers
)
from backend.historical_search import (
    search_similar_tickets
)
# from Uttej_Smart_ticket_assigner.backend.Test.candidate_recommender import (
#     # load_historical_data,
#     # generate_historical_embeddings,
#     search_similar_tickets
# )
# from backend.workload_calculator import (
#     get_workload_map
# )

DEFAULT_TOP_K = 20
WORKLOAD_LIMIT = 13
def get_historical_expertise(query):

    results = search_similar_tickets(
        query,
        historical_df,
        historical_embeddings,
        top_k=DEFAULT_TOP_K
    )

    counter = Counter()

    for result in results:
        counter[result["assignee"]] += 1

    return counter


def score_candidates(
    expertise_counter,
    workload_map,
    eligible_names
):

    recommendations = []

    max_workload = max(
        workload_map.values(),
        default=1)

    for engineer, expertise in (
        expertise_counter.items()
    ):

        if engineer not in eligible_names:
            continue

        workload = workload_map.get(
            engineer,
            0
        )

        workload_ratio = (
            workload / max_workload
        )

        score = (
            expertise +
            ((1 - workload_ratio) * 5)
        )

        if workload >= WORKLOAD_LIMIT:
            score *= 0.7

        recommendations.append({
            "engineer": engineer,
            "expertise": expertise,
            "workload": workload,
            "workload_ratio": round(
                workload_ratio,
                2
            ),
            "score": round(
                score,
                2
            )
        })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations
if __name__ == "__main__":

    query = """
    Need VIT creation for SCA findings from Black Duck scan.
    """

    task_type = classify_ticket(
        query
    )

    print(
        f"\nDetected Task Type: {task_type}"
    )
    print("=" * 60)
    print("LLM OUTPUT")
    print(task_type)
    print("=" * 60)
    
    eligible_engineers = (
        get_eligible_engineers(
            task_type
        )
    )
    print("Eligible Engineers")
    print(eligible_engineers)

    eligible_names = {
        engineer["engineer"]
        for engineer in eligible_engineers
    }
    
    print("Eligible Names")
    print(eligible_names)
    
    print(
        f"\nEligible Engineers: {len(eligible_names)}"
    )

    print(eligible_names)

    expertise_counter = (
        get_historical_expertise(
            query
        )
    )

    workload_map = (
        get_workload_map()
    )

    recommendations = (
        score_candidates(
            expertise_counter,
            workload_map,
            eligible_names
        )
    )

    print(
        "\nAssignment Recommendations:\n"
    )

    for rec in recommendations:

        print(
            f"""
Engineer: {rec['engineer']}
Expertise: {rec['expertise']}
Workload: {rec['workload']}
Load Ratio: {rec['workload_ratio']}
Score: {rec['score']}
"""
        )