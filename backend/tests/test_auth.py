# backend/tests/test_auth.py

import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.database import Base, engine

# Setup test database
@pytest.fixture(scope="module", autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.mark.asyncio
async def test_register_and_login():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # Register a new admin user
        register_data = {
            "username": "testadmin",
            "password": "admin123",
            "is_admin": True
        }
        response = await ac.post("/api/auth/register", json=register_data)
        assert response.status_code == 201
        data = response.json()
        assert data["username"] == "testadmin"

        # Login the same user
        login_data = {"username": "testadmin", "password": "admin123"}
        response = await ac.post("/api/auth/login", data=login_data)
        assert response.status_code == 200
        token = response.json()["access_token"]
        assert token is not None
