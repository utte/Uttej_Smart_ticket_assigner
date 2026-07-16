import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

EXCEL_FILE = (
    BASE_DIR /
    "data" /
    "Ticket_Assignment_Hackathon_Dataset.xlsx"
)


def get_eligible_engineers(task_type):

    roster_df = pd.read_excel(
        EXCEL_FILE,
        sheet_name="Team_Roster"
    )
    #print(roster_df.columns.tolist())
    eligible = []

    for _, row in roster_df.iterrows():

        skills = str(
            row["Task_Skills"]
        ).lower()
        print("Searching for :", repr(task_type.lower()))
        print("Against       :", repr(skills))

        if task_type.lower() in skills:
            print("MATCH FOUND:", row["Engineer"])
            eligible.append({
                "engineer": row["Engineer"],
                "role": row["Role"],
                "pod": row["Pod"]
            })
        # if task_type.lower() in skills:

        #     eligible.append({
        #         "engineer": row["Engineer"],
        #         "role": row["Role"],
        #         "pod": row["Pod"]
        #     })

    return eligible


if __name__ == "__main__":

    results = get_eligible_engineers(
        "code_review"
    )

    print("\nEligible Engineers:\n")

    for engineer in results:

        print(engineer)