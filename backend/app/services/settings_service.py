# app/services/settings_service.py

from app.config.db import get_collection

settings_col = get_collection("user_settings")
users_col = get_collection("users")

class SettingsService:
    async def update_consent(self, user_id: str, consent: bool) -> bool:
        await settings_col.update_one({"user_id": user_id}, {"$set": {"consent": consent}}, upsert=True)
        result = await users_col.update_one({"_id": user_id}, {"$set": {"consent_given": consent}})
        return result.modified_count > 0

    async def update_settings(self, user_id: str, dark_mode: bool = None, notifications_enabled: bool = None):
        update_data = {}
        if dark_mode is not None:
            update_data["dark_mode"] = dark_mode
        if notifications_enabled is not None:
            update_data["notifications_enabled"] = notifications_enabled
        if update_data:
            await settings_col.update_one({"user_id": user_id}, {"$set": update_data}, upsert=True)
        return update_data

    async def get_settings(self, user_id: str):
        doc = await settings_col.find_one({"user_id": user_id})
        if not doc:
            return {"dark_mode": False, "notifications_enabled": True, "consent": False}
        return {
            "dark_mode": doc.get("dark_mode", False),
            "notifications_enabled": doc.get("notifications_enabled", True),
            "consent": doc.get("consent", False)
        }
