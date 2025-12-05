# app/routes/auth.py

from fastapi import APIRouter, HTTPException
from app.models.user_model import UserRegister, UserLogin, TokenResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])
auth_service = AuthService()

@router.post("/register", response_model=TokenResponse)
async def register(user: UserRegister):
    try:
        return await auth_service.register_user(user)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login", response_model=TokenResponse)
async def login(user: UserLogin):
    try:
        return await auth_service.login_user(user)
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))
