# app/services/history_service.py

from app.config.db import get_collection
from datetime import datetime

history_col = get_collection("history")

async def add_history(user_id: str, mode: str, file_path: str, result: str, confidence: float):
    doc = {
        "user_id": user_id,
        "mode": mode,
        "file_path": file_path,
        "result": result,
        "confidence": confidence,
        "timestamp": datetime.utcnow()
    }
    result = await history_col.insert_one(doc)
    return str(result.inserted_id)

async def get_history(user_id: str):
    cursor = history_col.find({"user_id": user_id}).sort("timestamp", -1)
    history = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        history.append(doc)
    return history
