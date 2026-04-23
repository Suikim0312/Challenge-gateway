import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

@pytest.mark.asyncio
async def test_get_competitions():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/api/v1/competitions/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.asyncio
async def test_create_user_and_login():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        # Create user
        user_data = {
            "email": "testuser@example.com",
            "username": "testuser",
            "password": "testpassword"
        }
        response = await ac.post("/api/v1/auth/register", json=user_data)
        assert response.status_code in (200, 400) # 400 if already exists
        
        # Login
        login_data = {
            "username": "testuser",
            "password": "testpassword"
        }
        response = await ac.post("/api/v1/auth/login", data=login_data)
        assert response.status_code == 200
        assert "access_token" in response.json()
