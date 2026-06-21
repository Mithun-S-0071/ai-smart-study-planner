def calculate_task_stats(tasks):
    total = len(tasks)
    completed = len([t for t in tasks if t.get("status") == "completed"])
    pending = total - completed

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending
    }