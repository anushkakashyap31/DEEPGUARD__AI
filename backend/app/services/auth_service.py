# app/services/auth_service.py

from app.config.firebase_config import auth as firebase_auth
from app.config.db import get_collection
from fastapi import HTTPException
from passlib.hash import bcrypt
from jose import jwt
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
from app.models.user_model import UserRegister, UserLogin, TokenResponse, UserOut

load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 60 * 24

users_col = get_collection("users")


class AuthService:

    async def register_user(self, user: UserRegister) -> TokenResponse:
        # Check if email already exists
        if await users_col.find_one({"email": user.email}):
            raise HTTPException(status_code=400, detail="Email already registered")

        # Create Firebase user
        try:
            firebase_user = firebase_auth.create_user(
                email=user.email,
                password=user.password,
                display_name=user.name
            )
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Firebase error: {str(e)}")

        # Truncate password if longer than 72 bytes for bcrypt
        clean_password = user.password.strip()[:72]
        hashed_password = bcrypt.hash(clean_password)

        # Insert user into MongoDB
        user_doc = {
            "uid": firebase_user.uid,
            "name": user.name,
            "email": user.email,
            "password": hashed_password,
            "consent_given": False,
            "created_at": datetime.utcnow()
        }
        await users_col.insert_one(user_doc)

        # Generate JWT token
        token = jwt.encode(
            {"user_id": firebase_user.uid, "exp": datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRE_MINUTES)},
            SECRET_KEY,
            algorithm=ALGORITHM
        )

        return TokenResponse(
            token=token,
            user=UserOut(
                user_id=firebase_user.uid,
                name=user.name,
                email=user.email,
                consent_given=False
            )
        )

    async def login_user(self, user: UserLogin) -> TokenResponse:
        # Fetch Firebase user
        try:
            firebase_user = firebase_auth.get_user_by_email(user.email)
        except Exception:
            raise HTTPException(status_code=401, detail="Invalid email or password")

        # Fetch user from MongoDB
        db_user = await users_col.find_one({"uid": firebase_user.uid})
        if not db_user or not bcrypt.verify(user.password, db_user["password"]):
            raise HTTPException(status_code=401, detail="Invalid email or password")

        # Generate JWT token
        token = jwt.encode(
            {"user_id": firebase_user.uid, "exp": datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRE_MINUTES)},
            SECRET_KEY,
            algorithm=ALGORITHM
        )

        return TokenResponse(
            token=token,
            user=UserOut(
                user_id=firebase_user.uid,
                name=db_user["name"],
                email=db_user["email"],
                consent_given=db_user.get("consent_given", False)
            )
        )

    async def give_consent(self, user_id: str) -> bool:
        result = await users_col.update_one({"uid": user_id}, {"$set": {"consent_given": True}})
        return result.modified_count > 0
