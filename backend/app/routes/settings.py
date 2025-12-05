# app/routes/settings.py

from fastapi import APIRouter, HTTPException
from app.services.settings_service import SettingsService
from app.models.consent_model import ConsentModel

router = APIRouter(prefix="/settings", tags=["User Settings"])
settings_service = SettingsService()

@router.post("/consent")
async def give_consent(consent: ConsentModel):
    try:
        result = await settings_service.update_consent(consent.user_id, consent.consent)
        return {"message": "Consent updated", "status": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
