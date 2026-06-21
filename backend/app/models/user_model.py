from app.firebase.firebase_config import db


#CREATE USER
def create_user(data):
    doc_ref = db.collection("users").add(data)
    return {"id": doc_ref[1].id}


#GET USER BY ID
def get_user_by_id(user_id):
    doc = db.collection("users").document(user_id).get()

    if doc.exists:
        user = doc.to_dict()
        user["id"] = doc.id
        return user
    return None


#GET USER BY EMAIL
def get_user_by_email(email):
    docs = db.collection("users").where("email", "==", email).stream()

    for doc in docs:
        user = doc.to_dict()
        user["id"] = doc.id
        return user

    return None


#UPDATE USER
def update_user(user_id, data):
    db.collection("users").document(user_id).update(data)
    return {"message": "User updated successfully"}


#DELETE USER
def delete_user(user_id):
    db.collection("users").document(user_id).delete()
    return {"message": "User deleted successfully"}

#UPDATE PASSWORD
def update_password(email, new_password):
    users_ref = db.collection("users")
    docs = users_ref.where("email", "==", email).stream()

    for doc in docs:
        doc.reference.update({
            "password": new_password
        })
        return True

    return False