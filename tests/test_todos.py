import pytest

from app.auth import hash_password
from app.models import Todo, User
from tests.utils.factories import todo_payload, user_payload


async def create_user(db_session, email: str = "user@example.com"):
    user = User(email=email, password_hash=hash_password("password123"))
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


async def auth_headers(client, email: str = "user@example.com"):
    payload = user_payload(email=email)
    response = await client.post("/api/v1/auth/login", json=payload)
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.mark.asyncio
async def test_create_todo(client, db_session):
    user = await create_user(db_session, email="create@example.com")
    db_session.add_all([
        Todo(title="Seed 1", description="", priority=2, user_id=user.id),
        Todo(title="Seed 2", description="", priority=4, user_id=user.id),
    ])
    await db_session.commit()

    headers = await auth_headers(client, email="create@example.com")
    payload = todo_payload(title="New task")
    response = await client.post("/api/v1/todos", json=payload, headers=headers)
    assert response.status_code == 201
    assert response.json()["title"] == "New task"


@pytest.mark.asyncio
async def test_list_todos(client, db_session):
    user = await create_user(db_session, email="list@example.com")
    db_session.add_all([
        Todo(title="Seed 1", description="", priority=2, user_id=user.id),
        Todo(title="Seed 2", description="", priority=4, user_id=user.id),
        Todo(title="Seed 3", description="", priority=1, user_id=user.id),
    ])
    await db_session.commit()

    headers = await auth_headers(client, email="list@example.com")
    response = await client.get("/api/v1/todos", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) >= 3


@pytest.mark.asyncio
async def test_get_todo(client, db_session):
    user = await create_user(db_session, email="get@example.com")
    todo = Todo(title="Seed 1", description="", priority=2, user_id=user.id)
    db_session.add_all([
        todo,
        Todo(title="Seed 2", description="", priority=4, user_id=user.id),
    ])
    await db_session.commit()
    await db_session.refresh(todo)

    headers = await auth_headers(client, email="get@example.com")
    response = await client.get(f"/api/v1/todos/{todo.id}", headers=headers)
    assert response.status_code == 200
    assert response.json()["title"] == "Seed 1"


@pytest.mark.asyncio
async def test_update_todo(client, db_session):
    user = await create_user(db_session, email="update@example.com")
    todo = Todo(title="Seed 1", description="", priority=2, user_id=user.id)
    db_session.add_all([
        todo,
        Todo(title="Seed 2", description="", priority=4, user_id=user.id),
    ])
    await db_session.commit()
    await db_session.refresh(todo)

    headers = await auth_headers(client, email="update@example.com")
    response = await client.put(
        f"/api/v1/todos/{todo.id}",
        json={"title": "Updated", "priority": 5},
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Updated"


@pytest.mark.asyncio
async def test_delete_todo(client, db_session):
    user = await create_user(db_session, email="delete@example.com")
    todo = Todo(title="Seed 1", description="", priority=2, user_id=user.id)
    db_session.add_all([
        todo,
        Todo(title="Seed 2", description="", priority=4, user_id=user.id),
    ])
    await db_session.commit()
    await db_session.refresh(todo)

    headers = await auth_headers(client, email="delete@example.com")
    response = await client.delete(f"/api/v1/todos/{todo.id}", headers=headers)
    assert response.status_code == 204

    get_resp = await client.get(f"/api/v1/todos/{todo.id}", headers=headers)
    assert get_resp.status_code == 404
