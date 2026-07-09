from dotenv import load_dotenv
load_dotenv('.env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9', override=True)

from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)


class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TodoBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: Optional[str] = ""
    priority: int = Field(default=3, ge=1, le=5)
    due_date: Optional[date] = None


class TodoCreate(TodoBase):
    pass


class TodoUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=255)
    description: Optional[str] = None
    is_done: Optional[bool] = None
    priority: Optional[int] = Field(default=None, ge=1, le=5)
    due_date: Optional[date] = None


class TodoOut(TodoBase):
    id: int
    is_done: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class TodoStats(BaseModel):
    total: int
    done: int
    pending: int
    overdue: int
