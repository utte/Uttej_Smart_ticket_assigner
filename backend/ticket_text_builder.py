def build_ticket_text(ticket):

    short_description = str(ticket.get("Short Description", ""))
    description = str(ticket.get("Description", ""))
    comments = str(ticket.get("Additional Comments", ""))

    task_type = str(ticket.get("Task Type", ""))
    category = str(ticket.get("Category", ""))
    service_stream = str(ticket.get("Service Stream", ""))

    return f"""
Short Description:
{short_description}

Description:
{description}

Additional Comments:
{comments}

Task Type:
{task_type}

Category:
{category}

Service Stream:
{service_stream}
""".strip()