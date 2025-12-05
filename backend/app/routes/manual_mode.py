# app/routes/manual_mode.py

from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.services.manual_service import ManualService
from app.models.detection_model import DetectionResponse

router = APIRouter(prefix="/manual", tags=["Manual Mode"])
manual_service = ManualService()

@router.post("/detect", response_model=DetectionResponse)
async def manual_detect(user_id: str = Form(...), file: UploadFile = File(...)):
    try:
        return await manual_service.detect_file(user_id, file)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
