# app/models/detection_model.py

from pydantic import BaseModel, Field
from typing import Optional

class ManualDetectionRequest(BaseModel):
    user_id: str = Field(..., example="64f9d1a6e8b9a3c4e2f1b0c3")
    file_path: str = Field(..., example="uploads/video1.mp4")

class RealtimeDetectionRequest(BaseModel):
    user_id: str = Field(..., example="64f9d1a6e8b9a3c4e2f1b0c3")
    call_id: str = Field(..., example="call_12345")
    file_path: Optional[str] = Field(None, example="uploads/livecall.mp4")

class DetectionResponse(BaseModel):
    result: str = Field(..., example="fake")
    confidence: float = Field(..., example=92.5)
