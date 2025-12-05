# app/controllers/auth_controller.py

from app.services.auth_service import AuthService
from app.models.user_model import UserRegister, UserLogin
from fastapi import HTTPException

auth_service = AuthService()

async def register_user_controller(user: UserRegister):
    try:
        return await auth_service.register_user(user)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

async def login_user_controller(user: UserLogin):
    try:
        return await auth_service.login_user(user)
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))
