# app/config/constants.py
import os
from dotenv import load_dotenv
load_dotenv()

APP_NAME = "DeepGuard AI"
APP_VERSION = "1.0.0"

MONGO_URI = os.getenv("MONGODB_URI")
DATABASE_NAME = os.getenv("DATABASE_NAME", "DeepGuard_AI")

FIREBASE_CREDENTIALS = os.getenv("FIREBASE_CREDENTIALS")
FIREBASE_STORAGE_BUCKET = os.getenv("FIREBASE_STORAGE_BUCKET", "deepguard-ai-storage")

PORT = int(os.getenv("PORT", 8000))

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "mp4", "wav", "mp3"}
