#main.py

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

# Import controllers
from app.controllers import (
    auth_controller,
    manual_controller,
    realtime_controller,
    history_controller,
    settings_controller
)

# Import models
from app.models.user_model import UserRegister, UserLogin, TokenResponse
from app.models.detection_model import DetectionResponse
from app.models.consent_model import ConsentModel

# Initialize FastAPI
app = FastAPI(
    title="DeepGuard AI Backend",
    description="Backend API for DeepGuard AI - Deepfake Detection & Fraud Call Alerts",
    version="1.0.0"
)

# CORS settings
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:5000",
    "http://127.0.0.1:5000",
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ---------------------------
# Root & Health
# ---------------------------
@app.get("/")
def root():
    return {"message": "DeepGuard AI Backend is running!"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

# ---------------------------
# Authentication
# ---------------------------
@app.post("/auth/register", response_model=TokenResponse)
async def register(user: UserRegister):
    return await auth_controller.register_user_controller(user)

@app.post("/auth/login", response_model=TokenResponse)
async def login(user: UserLogin):
    return await auth_controller.login_user_controller(user)

# ---------------------------
# Manual Detection
# ---------------------------
@app.post("/manual/detect", response_model=DetectionResponse)
async def manual_detect(user_id: str = Form(...), file: UploadFile = File(...)):
    return await manual_controller.detect_manual_controller(user_id, file)

# ---------------------------
# Realtime Detection
# ---------------------------
@app.post("/realtime/detect", response_model=DetectionResponse)
async def realtime_detect(user_id: str = Form(...), call_id: str = Form(...), file: UploadFile = File(None)):
    return await realtime_controller.detect_realtime_controller(user_id, call_id, file)

# ---------------------------
# History
# ---------------------------
@app.get("/history")
async def get_history(user_id: str):
    return await history_controller.get_history_controller(user_id)

# ---------------------------
# Settings & Consent
# ---------------------------
@app.post("/settings/consent")
async def update_consent(consent: ConsentModel):
    return await settings_controller.update_consent_controller(consent)

@app.get("/settings")
async def get_settings(user_id: str):
    return await settings_controller.get_settings_controller(user_id)

@app.post("/settings/update")
async def update_settings(user_id: str, dark_mode: bool = None, notifications_enabled: bool = None):
    return await settings_controller.update_settings_controller(user_id, dark_mode, notifications_enabled)
  