import pytest
from tests.utils.factories import user_payload


@pytest.mark.asyncio
async def test_register_login_me(client):
    payload = user_payload()
    register = await client.post("/api/v1/auth/register", json=payload)
    assert register.status_code == 201

    login = await client.post("/api/v1/auth/login", json=payload)
    assert login.status_code == 200
    token = login.json()["access_token"]

    me = await client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == payload["email"]


@pytest.mark.asyncio
async def test_invalid_token(client):
    response = await client.get("/api/v1/auth/me", headers={"Authorization": "Bearer badtoken"})
    assert response.status_code == 401
