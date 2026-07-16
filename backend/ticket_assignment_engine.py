print("TICKET_ASSIGNMENT_ENGINE LOADED")
import  traceback
from backend.llm_classifier import (
    classify_ticket_llm
)

# from backend.ticket_classifier import (
#     classify_ticket
# )
from backend.ticket_classifier import (
    classify_ticket
)

from backend.skills_matcher import (
    get_eligible_engineers
)

from backend.workload_calculator import (
    get_workload_map
)

from backend.assignment_scorer import (
    get_historical_expertise,
    score_candidates
)

def recommend_assignee(
    query
):
    print("RECOMMEND_ASSIGNEE CALLED")
    # print(f"Task Type: {task_type}")
    # print(f"Eligible Engineers: {len(eligible_names)}")
    # print(f"Recommendations: {len(recommendations)}")
    # task_type = classify_ticket(
    # query
    # )
    try:

        task_type = classify_ticket_llm(
            query
        )
        print("TASK TYPE:", repr(task_type))
        print("=" * 50)
        print("QUERY:", query)
        print("TASK TYPE:", task_type)
        print("=" * 50)
    except Exception as e:
        print("LLM FAILED")
        traceback.print_exc()

        task_type = classify_ticket(query)

    # except Exception as e:

    #     print(
    #         f"LLM failed: {e}"
    #     )

    #     task_type = classify_ticket(
    #         query
    #     print(
    # f"LLM classified as: {task_type}"
    #        )

        print("=" * 50)
        print("QUERY:", query)
        print("TASK TYPE:", task_type)
        print("=" * 50)

        print(
     f"LLM classified as: {task_type}"
             
    )
    eligible_engineers = get_eligible_engineers(task_type)

    print("Eligible Engineers:")
    print(eligible_engineers)
    print("Count:", len(eligible_engineers))

    eligible_names = {
        engineer["engineer"]
        for engineer in eligible_engineers
    }

    print("Eligible Names:", eligible_names)

    expertise_counter = get_historical_expertise(query)

    print("Expertise:", expertise_counter)

    workload_map = get_workload_map()

    recommendations = score_candidates(
        expertise_counter,
        workload_map,
        eligible_names
    )

    print("Recommendations:", recommendations)   
        
#     eligible_engineers = (
#     get_eligible_engineers(
#         task_type
#     )
#     print("Eligible Engineers:")
#     print(eligible_engineers)
#     print("Count:", len(eligible_engineers))
#     Print("new")
#     print("Eligible Names:", eligible_names)
#     print("Expertise:", expertise_counter)
#     print("Recommendations:", recommendations)
# )
#     eligible_names = {
#     engineer["engineer"]

#     for engineer in eligible_engineers
# }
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
    if not recommendations:

        return {
        "error":
        "No eligible engineers found"
    }
    best_match = (
    recommendations[0]
)
    return {
    "recommended_engineer":
        best_match["engineer"],

    "task_type":
        task_type,

    "reasoning": {
        "similar_tickets":
            best_match["expertise"],

        "current_workload":
            best_match["workload"],

        "score":
            best_match["score"]
    },

    "top_5":
        recommendations[:6]
}

if __name__ == "__main__":

    query = """
    Need VIT creation for SCA findings from Black Duck scan.
    """

    result = (
        recommend_assignee(
            query
        )
    )

    print(result)
