import pytest
from httpx import AsyncClient, ASGITransport

from app.main import create_app
from app.db.base import Base
from app.db.dependencies import get_db
from tests.db import test_engine, TestSessionLocal


async def override_get_db():
    async with TestSessionLocal() as session:
        yield session


@pytest.fixture(scope="function")
async def client():
    app = create_app()

    # Override DB dependency
    app.dependency_overrides[get_db] = override_get_db

    # Create tables
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        yield client

    # Drop tables
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
async def student_token(client):
    await client.post(
        "/auth/register",
        json={
            "email": "student@example.com",
            "password": "password123",
        },
    )

    response = await client.post(
        "/auth/login",
        json={
            "email": "student@example.com",
            "password": "password123",
        },
    )

    return response.json()["access_token"]
