# app/models/user_model.py

from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserRegister(BaseModel):
    name: str = Field(..., example="Anushka Kashyap")
    email: EmailStr = Field(..., example="anushka@example.com")
    password: str = Field(..., min_length=6, example="strongpassword")

class UserLogin(BaseModel):
    email: EmailStr = Field(..., example="anushka@example.com")
    password: str = Field(..., min_length=6, example="strongpassword")

class UserOut(BaseModel):
    user_id: str
    name: str
    email: EmailStr
    consent_given: Optional[bool] = False

class TokenResponse(BaseModel):
    token: str
    user: UserOut
