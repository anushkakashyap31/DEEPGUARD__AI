# app/routes/realtime.py

from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.services.realtime_service import RealtimeService
from app.models.detection_model import DetectionResponse

router = APIRouter(prefix="/realtime", tags=["Realtime Detection"])
realtime_service = RealtimeService()

@router.post("/detect", response_model=DetectionResponse)
async def realtime_detect(user_id: str = Form(...), call_id: str = Form(...), file: UploadFile = File(None)):
    try:
        return await realtime_service.detect_call(user_id, call_id, file)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
