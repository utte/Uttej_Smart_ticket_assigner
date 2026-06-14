def build_ticket_text(ticket):

    description = str(ticket.get("Description", ""))
    comments = str(ticket.get("Additional Comments", ""))
    notes = str(ticket.get("Work Notes", ""))

    return f"""
{description}

{comments}

{notes}
""".strip()