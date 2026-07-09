import os
import pytest
from httpx import AsyncClient, ASGITransport
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from dotenv import load_dotenv

load_dotenv('.env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9', override=True)

from app.main import app
from app.database import Base, get_db
from app import models  # noqa: F401

MAIN_DB_URL = os.getenv("DATABASE_URL", "")
_parts = MAIN_DB_URL.rsplit("/", 1)
TEST_DB_URL = (_parts[0] + "/" + _parts[1] + "_test") if len(_parts) == 2 else MAIN_DB_URL


def _admin_db_url(db_url: str) -> str:
    parts = db_url.rsplit("/", 1)
    return parts[0] + "/postgres" if len(parts) == 2 else db_url


def _db_name(db_url: str) -> str:
    parts = db_url.rsplit("/", 1)
    return parts[1] if len(parts) == 2 else ""


@pytest.fixture(scope="session")
async def db_engine():
    from sqlalchemy.pool import NullPool

    admin_engine = create_async_engine(_admin_db_url(MAIN_DB_URL), poolclass=NullPool, isolation_level="AUTOCOMMIT")
    async with admin_engine.connect() as conn:
        db_name = _db_name(TEST_DB_URL)
        if db_name:
            exists = await conn.execute(text("SELECT 1 FROM pg_database WHERE datname=:name"), {"name": db_name})
            if not exists.scalar():
                await conn.execute(text(f'CREATE DATABASE "{db_name}"'))
    await admin_engine.dispose()

    main_engine = create_async_engine(MAIN_DB_URL, poolclass=NullPool)
    async with main_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await main_engine.dispose()

    engine = create_async_engine(TEST_DB_URL, poolclass=NullPool)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    await engine.dispose()


@pytest.fixture
async def db_session(db_engine):
    factory = async_sessionmaker(db_engine, class_=AsyncSession, expire_on_commit=False)
    async with factory() as session:
        for table in reversed(Base.metadata.sorted_tables):
            await session.execute(table.delete())
        await session.commit()
        yield session
        await session.rollback()


@pytest.fixture
async def client(db_session):
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c
    app.dependency_overrides.clear()
