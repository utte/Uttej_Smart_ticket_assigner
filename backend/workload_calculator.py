import pandas as pd
from pathlib import Path
from collections import Counter

BASE_DIR = Path(__file__).resolve().parent.parent

EXCEL_FILE = (
    BASE_DIR /
    "data" /
    "Ticket_Assignment_Hackathon_Dataset.xlsx"
)


def get_workload_map():

    active_df = pd.read_excel(
        EXCEL_FILE,
        sheet_name="Active_Assigned"
    )

    counter = Counter()

    for _, row in active_df.iterrows():

        assignee = row["Assignee"]

        counter[assignee] += 1

    return dict(counter)


if __name__ == "__main__":

    workload_map = get_workload_map()

    print("\nCurrent Workload:\n")

    for engineer, count in sorted(
        workload_map.items(),
        key=lambda x: x[1],
        reverse=True
    ):
        print(f"{engineer}: {count}")