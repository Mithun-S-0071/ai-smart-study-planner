from flask import Blueprint, jsonify
from app.firebase.firebase_config import db

subject_bp = Blueprint("subjects", __name__)

@subject_bp.route("/", methods=["GET"])
def get_subjects():
    try:
        subjects = []

        docs = db.collection("subjects").stream()

        for doc in docs:
            data = doc.to_dict()
            data["id"] = doc.id
            subjects.append(data)

        return jsonify(subjects), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500