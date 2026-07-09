from dotenv import load_dotenv
load_dotenv('.env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9', override=True)

from fastapi import FastAPI

from app.database import Base, engine
from app.routers import auth, todos

app = FastAPI(title="Todo List API", version="1.0.0")


@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get("/health")
async def health():
    return {"status": "ok"}


app.include_router(auth.router)
app.include_router(todos.router)
