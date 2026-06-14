from backend.ticket_text_builder import (
    build_ticket_text
)

task_types = []

for _, row in df.iterrows():

    ticket_text = build_ticket_text(
        row
    )

    task_types.append(
        classify_ticket(
            ticket_text
        )
    )

df["Task_Type"] = task_types