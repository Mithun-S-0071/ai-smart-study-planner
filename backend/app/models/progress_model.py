from app.firebase.firebase_config import db


# CREATE PROGRESS
def create_progress(data):
    doc_ref = db.collection("progress").add(data)
    return {"id": doc_ref[1].id}


# GET PROGRESS BY USER
def get_progress_by_user_id(user_id):
    docs = db.collection("progress").where("user_id", "==", user_id).stream()

    progress_list = []
    for doc in docs:
        progress = doc.to_dict()
        progress["id"] = doc.id
        progress_list.append(progress)

    return progress_list


# UPDATE PROGRESS
def update_progress_by_id(progress_id, data):
    db.collection("progress").document(progress_id).update(data)
    return {"message": "Progress updated successfully"}


# DELETE PROGRESS 
def delete_progress_by_id(progress_id):
    db.collection("progress").document(progress_id).delete()
    return {"message": "Progress deleted successfully"}