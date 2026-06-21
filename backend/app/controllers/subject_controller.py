from app.models.subject_model import (
    create_subject,
    get_subjects_by_user
)


def add_subject(data):
    if not data.get("user_id") or not data.get("name"):
        return {"error": "Invalid subject data"}

    create_subject(data)
    return {"message": "Subject added successfully"}


def get_subjects(user_id):
    subjects = get_subjects_by_user(user_id)
    return subjects