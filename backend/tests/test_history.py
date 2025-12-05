# app/tests/test_history.py

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_user_history():
    response = client.get("/history/?user_id=test_user_123")
    assert response.status_code == 200
    # response should be a list
    assert isinstance(response.json(), list)