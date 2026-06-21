def validate_task(data):
    required_fields = ["user_id", "subject", "title", "due_date", "priority"]

    for field in required_fields:
        if field not in data or not data[field]:
            return False, f"{field} is required"

    return True, "Valid"


def validate_user(data):
    if not data.get("username") or not data.get("email"):
        return False, "Username and email are required"

    return True, "Valid"