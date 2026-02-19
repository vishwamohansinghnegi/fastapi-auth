import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_full_auth_flow():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Signup
        reg = await ac.post("/auth/signup", json={"username": "test", "password": "123"})
        assert reg.status_code == 200
        
        # Login
        log = await ac.post("/auth/login", data={"username": "test", "password": "123"})
        assert log.status_code == 200
        token = log.json()["access_token"]
        
        # Access Protected Route
        headers = {"Authorization": f"Bearer {token}"}
        me = await ac.get("/users/me", headers=headers)
        assert me.status_code == 200