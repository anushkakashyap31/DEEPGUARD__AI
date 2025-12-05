# app/controllers/settings_controller.py

from app.services.settings_service import SettingsService
from app.models.consent_model import ConsentModel
from fastapi import HTTPException

settings_service = SettingsService()

async def update_consent_controller(consent: ConsentModel):
    try:
        result = await settings_service.update_consent(consent.user_id, consent.consent)
        return {"message": "Consent updated", "status": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

async def update_settings_controller(user_id: str, dark_mode: bool = None, notifications_enabled: bool = None):
    try:
        updated_data = await settings_service.update_settings(user_id, dark_mode, notifications_enabled)
        return {"message": "Settings updated", "updated": updated_data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

async def get_settings_controller(user_id: str):
    try:
        settings = await settings_service.get_settings(user_id)
        return {"user_id": user_id, "settings": settings}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
