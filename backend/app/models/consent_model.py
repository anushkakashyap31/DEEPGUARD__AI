# app/models/consent_model.py

from pydantic import BaseModel, Field

class ConsentModel(BaseModel):
    user_id: str = Field(..., example="64f9d1a6e8b9a3c4e2f1b0c3")
    consent: bool = Field(..., example=True)
