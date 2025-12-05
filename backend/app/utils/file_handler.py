# app/utils/file_handler.py

import os
from fastapi import UploadFile
from datetime import datetime
from app.config.constants import UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

async def save_file(file: UploadFile) -> str:
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    file_path = os.path.join(UPLOAD_FOLDER, f"{timestamp}_{file.filename}")
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)
    return file_path

def delete_file(file_path: str):
    if os.path.exists(file_path):
        os.remove(file_path)

