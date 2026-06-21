from app.models.task_model import (
    create_task,
    get_tasks_by_user,
    update_task_by_id,
    delete_task_by_id
)


def add_task(data):
    if not data.get("user_id") or not data.get("title"):
        return {"error": "Invalid task data"}

    create_task(data)
    return {"message": "Task created successfully"}


def get_tasks(user_id):
    tasks = get_tasks_by_user(user_id)
    return tasks


def update_task(task_id, data):
    update_task_by_id(task_id, data)
    return {"message": "Task updated successfully"}


def delete_task(task_id):
    delete_task_by_id(task_id)
    return {"message": "Task deleted successfully"}