from app.firebase.firebase_config import db


#CREATE SUBJECT
def create_subject(data):
    doc_ref = db.collection("subjects").add(data)
    return {"id": doc_ref[1].id}


#GET SUBJECTS BY USER
def get_subjects_by_user(user_id):
    docs = db.collection("subjects").where("user_id", "==", user_id).stream()

    subjects = []
    for doc in docs:
        subject = doc.to_dict()
        subject["id"] = doc.id   # 🔥 important
        subjects.append(subject)

    return subjects


#GET SUBJECT BY ID
def get_subject_by_id(subject_id):
    doc = db.collection("subjects").document(subject_id).get()

    if doc.exists:
        subject = doc.to_dict()
        subject["id"] = doc.id
        return subject

    return None


#UPDATE SUBJECT
def update_subject(subject_id, data):
    db.collection("subjects").document(subject_id).update(data)
    return {"message": "Subject updated successfully"}


#DELETE SUBJECT
def delete_subject(subject_id):
    db.collection("subjects").document(subject_id).delete()
    return {"message": "Subject deleted successfully"}