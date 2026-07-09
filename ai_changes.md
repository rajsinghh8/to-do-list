COMMIT_MESSAGE: Add FastAPI todo API with auth, filters, and tests
## Features Added
- Built FastAPI backend with JWT auth, health check, and async PostgreSQL setup
- Added extended todo endpoints: CRUD, search/filtering, overdue list, stats, priority updates, bulk complete, restore, and done/undone toggles
- Added pytest suite with async client fixtures and database setup

## Files Modified
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/start.sh — run uvicorn app on port 43839
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/start.bat — run uvicorn app on port 43839
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/pytest.ini — configure pytest asyncio session loop
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/server_logs.md — updated test/run logs

## Files Added
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/.env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9 — env vars for DB/JWT
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/requirements.txt — FastAPI + test dependencies
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/__init__.py — app package
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/database.py — async DB engine/session
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/models.py — user/todo models
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/schemas.py — Pydantic schemas
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/auth.py — JWT utilities and auth dependency
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/main.py — FastAPI entrypoint
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/routers/__init__.py — router package
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/routers/auth.py — auth endpoints
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/routers/todos.py — todo endpoints
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/__init__.py — test package
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/conftest.py — async DB/client fixtures
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/test_auth.py — auth tests
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/test_todos.py — todo tests
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/utils/__init__.py — test utils package
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/utils/factories.py — payload factories

## Secrets Extracted
- DATABASE_URL -> .env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9
- JWT_SECRET -> .env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9
- ACCESS_TOKEN_EXPIRE_MINUTES -> .env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9

## DB URLs Resolved
- postgresql://db:5432/test_db -> postgresql+asyncpg://generator_user:1234@localhost:5432/gen_45282ad903

## Test Results Summary
7 PASSED, 0 FAILED, 0 SKIPPED
