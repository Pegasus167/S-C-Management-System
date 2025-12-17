def test_missing_token_returns_401(client):
    response = client.post("/api/courses")
    assert response.status_code == 401


def test_student_cannot_access_mentor_route(client, student_token):
    response = client.post(
        "/api/courses",
        headers={"Authorization": f"Bearer {student_token}"},
        json={"title": "Illegal Course"}
    )
    assert response.status_code == 403
