def test_student_can_register(client):
    response = client.post(
        "/api/auth/register",
        json={
            "email": "student@test.com",
            "password": "strongpassword"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["role"] == "student"


def test_register_ignores_role_in_payload(client):
    response = client.post(
        "/api/auth/register",
        json={
            "email": "hacker@test.com",
            "password": "password",
            "role": "admin"
        }
    )
    assert response.status_code == 201
    assert response.json()["role"] == "student"

def test_user_can_login_and_receive_jwt(client, create_student):
    user = create_student()

    response = client.post(
        "/api/auth/login",
        json={
            "email": user["email"],
            "password": "password"
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_fails_with_wrong_password(client, create_student):
    user = create_student()

    response = client.post(
        "/api/auth/login",
        json={
            "email": user["email"],
            "password": "wrong"
        }
    )

    assert response.status_code == 401
