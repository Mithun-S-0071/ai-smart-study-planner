from flask import Blueprint, request, jsonify
from app.controllers.task_controller import (
    add_task,
    get_tasks,
    update_task,
    delete_task
)

task_bp = Blueprint("tasks", __name__)


# ADD TASK
@task_bp.route("/add", methods=["POST"])
def add_task_route():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"status": "error", "message": "No data provided"}), 400

        result = add_task(data)

        return jsonify({
            "status": "success",
            "data": result
        }), 201

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# GET TASKS BY USER
@task_bp.route("/user/<user_id>", methods=["GET"])
def get_tasks_route(user_id):
    try:
        tasks = get_tasks(user_id)

        return jsonify({
            "status": "success",
            "data": tasks
        }), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# UPDATE TASK
@task_bp.route("/update/<task_id>", methods=["PUT"])
def update_task_route(task_id):
    try:
        data = request.get_json()

        if not data:
            return jsonify({"status": "error", "message": "No update data"}), 400

        result = update_task(task_id, data)

        return jsonify({
            "status": "success",
            "message": "Task updated successfully",
            "data": result
        }), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# DELETE TASK
@task_bp.route("/delete/<task_id>", methods=["DELETE"])
def delete_task_route(task_id):
    try:
        result = delete_task(task_id)

        return jsonify({
            "status": "success",
            "message": "Task deleted successfully",
            "data": result
        }), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500