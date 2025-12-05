from typing import Optional

from fastapi import UploadFile

from app.services.history_service import add_history
from app.utils.file_handler import save_file
from app.models.detection_model import DetectionResponse
from app.services.audio_model_service import predict_audio


active_calls = {}  # {call_id: user_id}


class RealtimeService:
    async def detect_call(
        self,
        user_id: str,
        call_id: str,
        file: Optional[UploadFile] = None,
    ) -> DetectionResponse:
        file_path = None

        if file:
            file_path = await save_file(file)

            if file.content_type and file.content_type.startswith("audio/"):
                result, confidence = predict_audio(file_path)
            else:
                result = "real"
                confidence = 90.0
        else:
            result = "real"
            confidence = 90.0

        if file_path:
            await add_history(
                user_id=user_id,
                mode="realtime",
                file_path=file_path,
                result=result,
                confidence=confidence,
            )

        active_calls[call_id] = user_id
        return DetectionResponse(result=result, confidence=confidence)

    async def stop_call(self, user_id: str, call_id: str) -> bool:
        if call_id in active_calls and active_calls[call_id] == user_id:
            del active_calls[call_id]
            return True
        return False
