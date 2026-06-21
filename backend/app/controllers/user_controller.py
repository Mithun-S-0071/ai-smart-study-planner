from flask import request, jsonify
from app.firebase.firebase_config import db
from app.models.user_model import update_password

# REGISTER USER
def register_user():
    try:
        data = request.get_json()

        username = data.get("name")
        email = data.get("email")
        password = data.get("password")

        if not username or not email or not password:
            return jsonify({
                "error": "All fields required"
            }), 400

        user_data = {
            "username": username,
            "email": email,
            "password": password
        }

        db.collection("users").add(user_data)

        return jsonify({
            "message": "User registered successfully"
        }), 201

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# LOGIN USER
def login_user():
    try:
        data = request.get_json()

        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return jsonify({
                "error": "Email and password required"
            }), 400

        users = db.collection("users").stream()

        for user in users:
            user_data = user.to_dict()

            if (
                user_data.get("email") == email and
                user_data.get("password") == password
            ):
                return jsonify({
                    "message": "Login successful",
                    "user": user_data
                }), 200

        return jsonify({
            "error": "Invalid email or password"
        }), 401

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# RESET PASSWORD
def reset_password():
    try:
        data = request.get_json()

        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return jsonify({
                "error": "Email and password required"
            }), 400

        success = update_password(email, password)

        if success:
            return jsonify({
                "message": "Password updated successfully"
            }), 200

        return jsonify({
            "error": "User not found"
        }), 404

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500