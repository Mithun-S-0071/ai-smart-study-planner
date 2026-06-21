from flask import Blueprint, request, jsonify
from app.controllers.progress_controller import (
    add_progress,
    get_progress_by_user,
    update_progress,
    delete_progress,
    save_test_result   # NEW IMPORT
)

progress_bp = Blueprint("progress", __name__)


# ---------------- ADD NORMAL PROGRESS ----------------
@progress_bp.route("/add", methods=["POST"])
def add_progress_route():
    data = request.json
    return jsonify(add_progress(data)), 201


# ---------------- GET USER PROGRESS ----------------
@progress_bp.route("/user/<user_id>", methods=["GET"])
def get_progress_route(user_id):
    return jsonify(get_progress_by_user(user_id)), 200


# ---------------- UPDATE PROGRESS ----------------
@progress_bp.route("/update/<progress_id>", methods=["PUT"])
def update_progress_route(progress_id):
    data = request.json
    return jsonify(update_progress(progress_id, data)), 200


# ---------------- DELETE PROGRESS ----------------
@progress_bp.route("/delete/<progress_id>", methods=["DELETE"])
def delete_progress_route(progress_id):
    return jsonify(delete_progress(progress_id)), 200


# ---------------- SAVE MOCK TEST RESULT ----------------
@progress_bp.route("/save-test", methods=["POST"])
def save_test_route():
    return save_test_result()