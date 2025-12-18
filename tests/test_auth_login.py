async def test_user_can_login_with_correct_credentials(client):
    await client.post(
        "/auth/register",
        json={"email": "login@example.com", "password": "password123"}
    )

    response = await client.post(
        "/auth/login",
        json={"email": "login@example.com", "password": "password123"}
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


async def test_login_fails_with_wrong_password(client):
    await client.post(
        "/auth/register",
        json={"email": "wrongpass@example.com", "password": "password123"},
    )

    response = await client.post(
        "/auth/login",
        json={"email": "wrongpass@example.com", "password": "wrongpassword"},
    )

    assert response.status_code == 401


async def test_login_fails_for_nonexistent_user(client):
    response = await client.post(
        "/auth/login",
        json={"email": "ghost@example.com", "password": "password123"},
    )

    assert response.status_code == 401
