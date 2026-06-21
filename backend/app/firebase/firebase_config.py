import firebase_admin
from firebase_admin import credentials, firestore
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
cred_path = os.path.join(BASE_DIR, "firebase_key.json")

# Prevent duplicate initialization during Flask reload
if not firebase_admin._apps:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)

# Firestore instance
firestore_db = firestore.client()

# Alias for old code compatibility
db = firestore_db

print("Firebase connected successfully")