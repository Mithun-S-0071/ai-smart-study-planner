from app.firebase.firebase_config import db


#CREATE TASK
def create_task(data):
    doc_ref = db.collection("tasks").add(data)
    return {"id": doc_ref[1].id}


#GET TASKS BY USER
def get_tasks_by_user(user_id):
    docs = db.collection("tasks").where("user_id", "==", user_id).stream()

    tasks = []
    for doc in docs:
        task = doc.to_dict()
        task["id"] = doc.id 
        tasks.append(task)

    return tasks


#GET TASK BY ID
def get_task_by_id(task_id):
    doc = db.collection("tasks").document(task_id).get()

    if doc.exists:
        task = doc.to_dict()
        task["id"] = doc.id
        return task

    return None


#UPDATE TASK
def update_task_by_id(task_id, data):
    db.collection("tasks").document(task_id).update(data)
    return {"message": "Task updated successfully"}


#DELETE TASK
def delete_task_by_id(task_id):
    db.collection("tasks").document(task_id).delete()
    return {"message": "Task deleted successfully"}