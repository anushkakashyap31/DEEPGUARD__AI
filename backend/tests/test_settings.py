# app/tests/test_settings.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_give_consent():
    payload = {"user_id": "test_user_123", "consent": True}
    response = client.post("/settings/consent", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] is True
