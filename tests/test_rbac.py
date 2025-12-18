# def test_missing_token_returns_401(client):
#     response = client.post("/api/courses")
#     assert response.status_code == 401

# def test_student_cannot_access_mentor_route(client, student_token):
#     response = client.post(
#         "/api/courses",
#         headers={"Authorization": f"Bearer {student_token}"},
#         json={"title": "Illegal Course"}
#     )
#     assert response.status_code == 403

async def test_missing_token_returns_401(client):
    response = await client.get("/protected/student")
    assert response.status_code == 401

async def test_student_can_access_student_route(client, student_token):
    response = await client.get(
        "/protected/student",
        headers={"Authorization": f"Bearer {student_token}"}
    )
    assert response.status_code == 200


async def test_student_cannot_access_mentor_route(client, student_token):
    response = await client.get(
        "/protected/mentor",
        headers={"Authorization": f"Bearer {student_token}"}
    )
    assert response.status_code == 403

