# Todo List Backend

Spring Boot backend for a todo list application with JWT authentication, PostgreSQL, Swagger docs, and WebSocket echo endpoint.

## Tech Stack
- Java 17, Spring Boot 3
- PostgreSQL
- JWT (HS256)
- Spring Data JPA + Validation
- Swagger UI at `/docs`

## Run Locally

```bash
mvn compile -q
chmod +x ./start.sh
./start.sh
```

App runs on: `http://localhost:51445`

Health check:
```bash
curl -s http://localhost:51445/actuator/health
```

## Docker

```bash
docker compose up --build
```

## Environment Variables
- `JWT_SECRET` (optional) – fallback `dev-secret-key`
- `SPRING_DATASOURCE_URL` (Docker override)
- `SPRING_DATASOURCE_USERNAME`
- `SPRING_DATASOURCE_PASSWORD`

## API Endpoints

| Method | Path | Description |
|---|---|---|
| POST | /api/v1/auth/register | Register user |
| POST | /api/v1/auth/login | Login user |
| POST | /api/v1/auth/refresh | Refresh token |
| POST | /api/v1/todos | Create todo |
| GET | /api/v1/todos | List todos (filters: status, priority, dueDate, offset, limit) |
| GET | /api/v1/todos/{id} | Get todo |
| PUT | /api/v1/todos/{id} | Update todo |
| PATCH | /api/v1/todos/{id}/done | Mark complete |
| DELETE | /api/v1/todos/{id} | Soft delete |

## WebSocket

Echo endpoint:
- `ws://localhost:51445/ws/echo`

## Swagger
- UI: `http://localhost:51445/docs`
- OpenAPI: `http://localhost:51445/api-docs`
