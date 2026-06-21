from flask import Blueprint, jsonify
from app.firebase.firebase_config import db

material_bp = Blueprint("material_bp", __name__)

@material_bp.route("/api/materials", methods=["GET"])
def get_materials():
    materials = []

    docs = db.collection("materials").stream()

    for doc in docs:
        materials.append(doc.to_dict())

    return jsonify(materials)