# app/config/firebase_config.py
import firebase_admin
from firebase_admin import credentials, auth, firestore, storage
from app.config.constants import FIREBASE_CREDENTIALS, FIREBASE_STORAGE_BUCKET

cred = credentials.Certificate(FIREBASE_CREDENTIALS)
firebase_app = firebase_admin.initialize_app(
    cred,
    {"storageBucket": FIREBASE_STORAGE_BUCKET}
)

db = firestore.client()
bucket = storage.bucket()
print("Firebase Admin SDK initialized successfully")
