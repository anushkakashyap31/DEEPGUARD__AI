# app/controllers/history_controller.py

from app.services.history_service import get_history
from fastapi import HTTPException

async def get_history_controller(user_id: str):
    try:
        return await get_history(user_id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
