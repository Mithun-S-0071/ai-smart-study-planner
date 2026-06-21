from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()


def create_app():
    app = Flask(__name__)

    # CONFIGURATION
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev_secret_key")

    # ENABLE CORS
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # INITIALIZE FIREBASE
    try:
        from app.firebase.firebase_config import db
        print("Firebase connected successfully")
    except Exception as e:
        print("Firebase connection error:", e)

    # REGISTER ROUTES
    from app.routes.user_routes import user_bp
    from app.routes.subject_routes import subject_bp
    from app.routes.task_routes import task_bp
    from app.routes.progress_routes import progress_bp

    app.register_blueprint(user_bp, url_prefix="/api/users")
    app.register_blueprint(subject_bp, url_prefix="/api/subjects")
    app.register_blueprint(task_bp, url_prefix="/api/tasks")
    app.register_blueprint(progress_bp, url_prefix="/api/progress")

    # HEALTH CHECK ROUTE
    @app.route("/")
    def home():
        return jsonify({
            "status": "success",
            "message": "Student Study Planner Backend Running 🚀"
        })

    # GLOBAL ERROR HANDLER
    @app.errorhandler(Exception)
    def handle_exception(e):
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

    return app