# backend/tests/test_sweets.py

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.database import Base, get_db
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# ✅ Use a separate SQLite test database file
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_sweets.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ✅ Create all tables before tests run
Base.metadata.create_all(bind=engine)


# Override dependency to use test DB
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db


@pytest.mark.asyncio
async def test_sweet_operations():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        
        # 1️⃣ Register and login as admin
        await ac.post("/api/auth/register", json={
            "username": "admin_user",
            "password": "admin123",
            "is_admin": True
        })
        login_res = await ac.post("/api/auth/login", data={
            "username": "admin_user",
            "password": "admin123"
        })
        token = login_res.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        # 2️⃣ Add a sweet
        sweet_data = {
            "name": "Laddu",
            "category": "Indian",
            "price": 15.5,
            "quantity": 30
        }
        res = await ac.post("/api/sweets", json=sweet_data, headers=headers)
        assert res.status_code == 201
        sweet_id = res.json()["id"]

        # 3️⃣ Search sweet by name
        search_res = await ac.get("/api/sweets/search?name=Laddu", headers=headers)
        assert search_res.status_code == 200
        results = search_res.json()
        assert any("Laddu" in sweet["name"] for sweet in results)

        # 4️⃣ Update sweet price
        update_data = {
            "name": "Laddu",
            "category": "Indian",
            "price": 20.0,
            "quantity": 30
        }
        update_res = await ac.put(f"/api/sweets/{sweet_id}", json=update_data, headers=headers)
        assert update_res.status_code == 200
        assert update_res.json()["price"] == 20.0

        # 5️⃣ Purchase sweet
        purchase_res = await ac.post(f"/api/sweets/{sweet_id}/purchase?quantity=5", headers=headers)
        assert purchase_res.status_code == 200
        assert purchase_res.json()["quantity"] == 25

        # 6️⃣ Restock sweet
        restock_res = await ac.post(f"/api/sweets/{sweet_id}/restock?quantity=10", headers=headers)
        assert restock_res.status_code == 200
        assert restock_res.json()["quantity"] == 35

        # 7️⃣ Delete sweet
        delete_res = await ac.delete(f"/api/sweets/{sweet_id}", headers=headers)
        assert delete_res.status_code == 200

        # 8️⃣ Confirm sweet deletion
        get_res = await ac.get("/api/sweets", headers=headers)
        assert all(sweet["id"] != sweet_id for sweet in get_res.json())
