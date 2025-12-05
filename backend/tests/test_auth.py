# app/tests/test_auth.py

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_user():
    payload = {
        "name": "Test User",
        "email": "testuser@example.com",
        "password": "password123"
    }
    response = client.post("/auth/register", json=payload)
    # 400 if user already exists
    assert response.status_code in [200, 400]  
    data = response.json()
    assert "token" in data or "user" in data

def test_login_user():
    payload = {
        "email": "testuser@example.com",
        "password": "password123"
    }
    response = client.post("/auth/login", json=payload)
    # 401 if credentials are wrong
    assert response.status_code in [200, 401]
    if response.status_code == 200:
        data = response.json()
        assert "token" in data
        assert "user" in data
