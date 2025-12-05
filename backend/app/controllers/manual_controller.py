# app/controllers/manual_controller.py

from app.services.manual_service import ManualService
from fastapi import UploadFile, HTTPException

manual_service = ManualService()

async def detect_manual_controller(user_id: str, file: UploadFile):
    try:
        return await manual_service.detect_file(user_id, file)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
