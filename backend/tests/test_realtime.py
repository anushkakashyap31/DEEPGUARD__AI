# app/tests/test_realtime.py
import pytest
from fastapi.testclient import TestClient
from app.main import app
from io import BytesIO

client = TestClient(app)

def test_realtime_detect():
    test_file = BytesIO(b"fake audio content")
    response = client.post(
        "/realtime/detect",
        data={"user_id": "test_user_123", "call_id": "call_001"},
        files={"file": ("call.mp3", test_file, "audio/mpeg")}
    )
    assert response.status_code == 200
    assert "result" in response.json()
