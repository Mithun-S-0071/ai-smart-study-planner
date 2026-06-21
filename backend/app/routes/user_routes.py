from flask import Blueprint, request, jsonify
from app.firebase.firebase_config import db

# KEEP SAME BLUEPRINT NAME
user_bp = Blueprint("user", __name__, url_prefix="/api/users")


# ---------------- REGISTER ----------------
@user_bp.route("/register", methods=["POST"])
def register():
    try:
        data = request.get_json()

        print("Incoming Register Data:", data)

        username = data.get("username")
        email = data.get("email")
        password = data.get("password")

        if not username or not email or not password:
            return jsonify({
                "error": "All fields required"
            }), 400

        # Check if user already exists
        existing_users = db.collection("users")\
            .where("email", "==", email)\
            .stream()

        if list(existing_users):
            return jsonify({
                "error": "User already exists"
            }), 400

        # Save new user
        db.collection("users").add({
            "username": username,
            "email": email,
            "password": password
        })

        return jsonify({
            "message": "Registration successful"
        }), 201

    except Exception as e:
        print("Register Error:", str(e))
        return jsonify({
            "error": str(e)
        }), 500


# ---------------- LOGIN ----------------
@user_bp.route("/login", methods=["POST"])
def login():
    try:
        data = request.get_json()

        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return jsonify({
                "error": "Email and password required"
            }), 400

        users = db.collection("users")\
            .where("email", "==", email)\
            .stream()

        user_list = list(users)

        if len(user_list) == 0:
            return jsonify({
                "error": "User not found"
            }), 404

        user_data = user_list[0].to_dict()

        if user_data["password"] != password:
            return jsonify({
                "error": "Invalid password"
            }), 401

        return jsonify({
            "message": "Login successful",
            "user": {
                "username": user_data["username"],
                "email": user_data["email"]
            }
        }), 200

    except Exception as e:
        print("Login Error:", str(e))
        return jsonify({
            "error": str(e)
        }), 500


# ---------------- RESET PASSWORD ----------------
@user_bp.route("/reset-password", methods=["PUT"])
def reset_password():
    try:
        data = request.get_json()

        email = data.get("email")
        new_password = data.get("new_password")

        if not email or not new_password:
            return jsonify({
                "error": "Email and new password required"
            }), 400

        users = db.collection("users")\
            .where("email", "==", email)\
            .stream()

        user_list = list(users)

        if len(user_list) == 0:
            return jsonify({
                "error": "User not found"
            }), 404

        doc_id = user_list[0].id

        db.collection("users").document(doc_id).update({
            "password": new_password
        })

        return jsonify({
            "message": "Password reset successful"
        }), 200

    except Exception as e:
        print("Reset Password Error:", str(e))
        return jsonify({
            "error": str(e)
        }), 500