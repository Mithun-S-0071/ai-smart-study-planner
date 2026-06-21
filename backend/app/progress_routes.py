from flask import Blueprint, request, jsonify
from app.controllers.progress_controller import (
    add_progress,
    get_progress_by_user,
    update_progress,
    delete_progress
)

# Create Blueprint
progress_bp = Blueprint("progress", __name__)


# ADD PROGRESS
@progress_bp.route("/add", methods=["POST"])
def add_progress_route():
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "status": "error",
                "message": "No data provided"
            }), 400

        result = add_progress(data)

        return jsonify({
            "status": "success",
            "data": result
        }), 201

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# GET PROGRESS BY USER
@progress_bp.route("/user/<user_id>", methods=["GET"])
def get_progress_route(user_id):
    try:
        result = get_progress_by_user(user_id)

        return jsonify({
            "status": "success",
            "data": result
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# UPDATE PROGRESS
@progress_bp.route("/update/<progress_id>", methods=["PUT"])
def update_progress_route(progress_id):
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "status": "error",
                "message": "No update data provided"
            }), 400

        result = update_progress(progress_id, data)

        return jsonify({
            "status": "success",
            "message": "Progress updated successfully",
            "data": result
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# DELETE PROGRESS
@progress_bp.route("/delete/<progress_id>", methods=["DELETE"])
def delete_progress_route(progress_id):
    try:
        result = delete_progress(progress_id)

        return jsonify({
            "status": "success",
            "message": "Progress deleted successfully",
            "data": result
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500