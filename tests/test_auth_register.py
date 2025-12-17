from fastapi.testclient import TestClient
from app.main import create_app

client = TestClient(create_app())

def test_user_can_register():
    response = client.post(
        "/auth/register",
        json={"email": "user@example.com", "password": "password123"}
    )

    assert response.status_code == 201
