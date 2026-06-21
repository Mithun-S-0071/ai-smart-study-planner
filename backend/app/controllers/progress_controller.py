from flask import request
from datetime import datetime

from app.models.progress_model import (
    create_progress,
    get_progress_by_user_id,
    update_progress_by_id,
    delete_progress_by_id
)

from app.firebase.firebase_config import db


# ---------------- NORMAL PROGRESS ----------------
def add_progress(data):
    return create_progress(data)


def get_progress_by_user(user_id):
    return get_progress_by_user_id(user_id)


def update_progress(progress_id, data):
    return update_progress_by_id(progress_id, data)


def delete_progress(progress_id):
    return delete_progress_by_id(progress_id)


# ---------------- SAVE MOCK TEST RESULT ----------------
def save_test_result():
    try:
        data = request.get_json()

        user_id = data.get("user_id")
        subject = data.get("subject")
        topic = data.get("topic")
        score = data.get("score")
        total_questions = data.get("total_questions")

        if not user_id or not subject or not topic:
            return {
                "error": "Missing required fields"
            }, 400

        percentage = (
            score / total_questions
        ) * 100

        result_data = {
            "user_id": user_id,
            "subject": subject,
            "topic": topic,
            "score": score,
            "total_questions": total_questions,
            "percentage": percentage,
            "completed_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

        # Save in Firebase
        db.collection("test_results").add(
            result_data
        )

        return {
            "message":
            "Mock test result saved successfully",
            "data": result_data
        }, 201

    except Exception as e:
        print(
            "Save Test Error:",
            str(e)
        )

        return {
            "error": str(e)
        }, 500