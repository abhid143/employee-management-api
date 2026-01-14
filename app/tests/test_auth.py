from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login_and_get_token():
    response = client.post("/api/v1/auth/login", json={
        "username": "admin",
        "password": "admin"
    })
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
