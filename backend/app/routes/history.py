# app/routes/history.py

from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict
from app.services.history_service import get_history

router = APIRouter(prefix="/history", tags=["User History"])

@router.get("/", response_model=List[Dict])
async def get_user_history(user_id: str = Query(...)):
    try:
        return await get_history(user_id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
