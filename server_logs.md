# Server Logs [Iteration 0]

## Platform - OS + python version
- OS: linux
- Python: 3.14.4

## Database
- Original URLs : postgresql://db:5432/test_db
- Resolved URLs : postgresql+asyncpg://generator_user:1234@localhost:5432/gen_45282ad903
- Env file      : .env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9

## Start Script - which script was used
- start.sh (PORT=43839)

## Files Generated / Modified
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/.env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9 - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/__init__.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/database.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/models.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/schemas.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/auth.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/main.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/routers/__init__.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/routers/auth.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/app/routers/todos.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/__init__.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/conftest.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/test_auth.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/test_todos.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/utils/__init__.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/tests/utils/factories.py - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/pytest.ini - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/requirements.txt - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/start.sh - OK
- /home/raj/fast_api_generator_backend/outputs/f5132b3f-af6c-42ed-bd8c-bd6bfe860be9/start.bat - OK

## API Test Results

| Method | Path | Status | HTTP Code | Notes |
|---|---|---:|---:|---|
| GET | /health | PASSED | 200 | Health check OK |
| POST | /api/v1/auth/register | PASSED | 201 | Register user |
| POST | /api/v1/auth/login | PASSED | 200 | Login user |
| GET | /api/v1/auth/me | PASSED | 200 | Current user |
| POST | /api/v1/todos | PASSED | 201 | Create todo |
| GET | /api/v1/todos | PASSED | 200 | List todos |
| GET | /api/v1/todos/{id} | PASSED | 200 | Get todo |
| PUT | /api/v1/todos/{id} | PASSED | 200 | Update todo |
| DELETE | /api/v1/todos/{id} | PASSED | 204 | Soft delete |

## Errors Fixed This Iteration
1. tests/conftest.py -> missing test DB -> auto-create test database before running fixtures.
2. pytest.ini/tests/conftest.py -> event loop mismatch errors -> set session loop scope and clear tables per test.

## Still Failing
- None
