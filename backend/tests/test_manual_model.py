# app/tests/test_manual_mode.py
import pytest
from fastapi.testclient import TestClient
from app.main import app
from io import BytesIO

client = TestClient(app)

def test_manual_detect():
    test_file = BytesIO(b"fake video content")
    response = client.post(
        "/manual/detect",
        data={"user_id": "test_user_123"},
        files={"file": ("test.mp4", test_file, "video/mp4")}
    )
    assert response.status_code == 200
    assert "result" in response.json()
