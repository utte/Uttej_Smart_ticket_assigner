REQUIRED_SHEETS = [
    "Team_Roster",
    "Availability",
    "Historical_Tickets",
    "Active_Assigned",
    "Incoming_Queue"
]


def validate_sheets(sheets):

    missing = []

    for sheet in REQUIRED_SHEETS:
        if sheet not in sheets:
            missing.append(sheet)

    if missing:
        raise Exception(
            f"Missing sheets: {missing}"
        )

    print("✓ Sheet validation passed")