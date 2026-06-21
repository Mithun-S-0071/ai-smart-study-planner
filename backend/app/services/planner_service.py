def generate_study_plan(tasks):
    """
    Simple logic:
    Sort tasks by priority and date
    """

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    sorted_tasks = sorted(
        tasks,
        key=lambda x: (
            priority_order.get(x.get("priority", "Low"), 3),
            x.get("due_date", "")
        )
    )

    return sorted_tasks