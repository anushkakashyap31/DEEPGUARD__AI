from fastapi import UploadFile

from app.services.history_service import add_history
from app.utils.file_handler import save_file
from app.models.detection_model import DetectionResponse
from app.services.audio_model_service import predict_audio


class ManualService:
    async def detect_file(self, user_id: str, file: UploadFile) -> DetectionResponse:
        # 1. File save
        file_path = await save_file(file)

        # 2. Audio hai to model se predict, warna placeholder
        if file.content_type and file.content_type.startswith("audio/"):
            result, confidence = predict_audio(file_path)
        else:
            # abhi ke liye image/video ke liye dummy
            result = "real"
            confidence = 90.0

        # 3. History me save
        await add_history(
            user_id=user_id,
            mode="manual",
            file_path=file_path,
            result=result,
            confidence=confidence,
        )

        # 4. Response
        return DetectionResponse(result=result, confidence=confidence)
