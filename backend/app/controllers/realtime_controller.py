# app/controllers/realtime_controller.py

from app.services.realtime_service import RealtimeService
from fastapi import UploadFile, HTTPException

realtime_service = RealtimeService()

async def detect_realtime_controller(user_id: str, call_id: str, file: UploadFile = None):
    try:
        return await realtime_service.detect_call(user_id, call_id, file)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
