def classify_ticket(text):

    text = text.lower()

    if "code review" in text:
        return "code_review"

    if "false positive" in text:
        return "false_positive_review"

    if "test run" in text:
        return "testrun_creation"

    if "vit" in text:
        return "vit_creation"

    if "defect" in text:
        return "defect_creation"

    if "secapi" in text:
        return "secapi_issue"

    if "onboard" in text:
        return "dast_onboarding"

    return "unknown"