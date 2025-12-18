async def test_user_can_register(client):
    response = await client.post(
        "/auth/register",
        json={"email": "user@example.com", "password": "password123"}
    )
    assert response.status_code == 201

async def test_register_ignores_role_in_payload(client):
    response = await client.post(
        "/auth/register",
        json={
            "email": "evil@example.com",
            "password": "password123",
            "role": "admin",
        },
    )

    assert response.status_code == 201
    assert response.json()["role"] == "student"


async def test_register_fails_for_duplicate_email(client):
    payload = {"email": "dup@example.com", "password": "password123"}

    await client.post("/auth/register", json=payload)
    response = await client.post("/auth/register", json=payload)

    assert response.status_code == 409

