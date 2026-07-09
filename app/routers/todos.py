from dotenv import load_dotenv
load_dotenv('.env_f5132b3f-af6c-42ed-bd8c-bd6bfe860be9', override=True)

from datetime import date
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import and_, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import get_current_user
from app.database import get_db
from app.models import Todo, User
from app.schemas import TodoCreate, TodoOut, TodoStats, TodoUpdate

router = APIRouter(prefix="/api/v1/todos", tags=["todos"])


def _base_query(user_id: int, include_deleted: bool = False):
    query = select(Todo).where(Todo.user_id == user_id)
    if not include_deleted:
        query = query.where(Todo.is_deleted.is_(False))
    return query


@router.post("", response_model=TodoOut, status_code=201)
async def create_todo(
    payload: TodoCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    todo = Todo(
        title=payload.title,
        description=payload.description or "",
        priority=payload.priority,
        due_date=payload.due_date,
        user_id=current_user.id,
    )
    db.add(todo)
    await db.commit()
    await db.refresh(todo)
    return todo


@router.get("", response_model=List[TodoOut])
async def list_todos(
    status: Optional[str] = Query(default=None, description="done|pending|all"),
    priority: Optional[int] = None,
    due_before: Optional[date] = None,
    due_after: Optional[date] = None,
    q: Optional[str] = None,
    offset: int = 0,
    limit: int = Query(default=100, le=200),
    include_deleted: bool = False,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = _base_query(current_user.id, include_deleted=include_deleted)
    if status == "done":
        query = query.where(Todo.is_done.is_(True))
    elif status == "pending":
        query = query.where(Todo.is_done.is_(False))
    if priority is not None:
        query = query.where(Todo.priority == priority)
    if due_before:
        query = query.where(Todo.due_date.is_not(None)).where(Todo.due_date < due_before)
    if due_after:
        query = query.where(Todo.due_date.is_not(None)).where(Todo.due_date > due_after)
    if q:
        query = query.where(or_(Todo.title.ilike(f"%{q}%"), Todo.description.ilike(f"%{q}%")))
    query = query.order_by(Todo.created_at.desc()).offset(offset).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())


@router.get("/overdue", response_model=List[TodoOut])
async def overdue_todos(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    today = date.today()
    query = _base_query(current_user.id).where(
        and_(Todo.is_done.is_(False), Todo.due_date.is_not(None), Todo.due_date < today)
    )
    result = await db.execute(query)
    return list(result.scalars().all())


@router.get("/stats", response_model=TodoStats)
async def todo_stats(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    base = _base_query(current_user.id)
    total = await db.scalar(select(func.count()).select_from(base.subquery()))
    done = await db.scalar(
        select(func.count()).select_from(_base_query(current_user.id).where(Todo.is_done.is_(True)).subquery())
    )
    pending = await db.scalar(
        select(func.count()).select_from(_base_query(current_user.id).where(Todo.is_done.is_(False)).subquery())
    )
    overdue = await db.scalar(
        select(func.count()).select_from(
            _base_query(current_user.id)
            .where(Todo.is_done.is_(False))
            .where(Todo.due_date.is_not(None))
            .where(Todo.due_date < date.today())
            .subquery()
        )
    )
    return TodoStats(total=total or 0, done=done or 0, pending=pending or 0, overdue=overdue or 0)


@router.get("/{todo_id}", response_model=TodoOut)
async def get_todo(
    todo_id: int,
    include_deleted: bool = False,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = _base_query(current_user.id, include_deleted=include_deleted).where(Todo.id == todo_id)
    result = await db.execute(query)
    todo = result.scalars().first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@router.put("/{todo_id}", response_model=TodoOut)
async def update_todo(
    todo_id: int,
    payload: TodoUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(_base_query(current_user.id).where(Todo.id == todo_id))
    todo = result.scalars().first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    update_data = payload.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(todo, field, value)
    await db.commit()
    await db.refresh(todo)
    return todo


@router.patch("/{todo_id}/done", response_model=TodoOut)
async def mark_done(
    todo_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(_base_query(current_user.id).where(Todo.id == todo_id))
    todo = result.scalars().first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo.is_done = True
    await db.commit()
    await db.refresh(todo)
    return todo


@router.patch("/{todo_id}/undone", response_model=TodoOut)
async def mark_undone(
    todo_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(_base_query(current_user.id).where(Todo.id == todo_id))
    todo = result.scalars().first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo.is_done = False
    await db.commit()
    await db.refresh(todo)
    return todo


@router.patch("/{todo_id}/priority", response_model=TodoOut)
async def set_priority(
    todo_id: int,
    priority: int = Query(ge=1, le=5),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(_base_query(current_user.id).where(Todo.id == todo_id))
    todo = result.scalars().first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo.priority = priority
    await db.commit()
    await db.refresh(todo)
    return todo


@router.post("/bulk-complete", response_model=List[TodoOut])
async def bulk_complete(
    todo_ids: List[int],
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(_base_query(current_user.id).where(Todo.id.in_(todo_ids)))
    todos = result.scalars().all()
    if not todos:
        raise HTTPException(status_code=404, detail="Todos not found")
    for todo in todos:
        todo.is_done = True
    await db.commit()
    return list(todos)


@router.patch("/{todo_id}/restore", response_model=TodoOut)
async def restore_todo(
    todo_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(_base_query(current_user.id, include_deleted=True).where(Todo.id == todo_id))
    todo = result.scalars().first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo.is_deleted = False
    await db.commit()
    await db.refresh(todo)
    return todo


@router.delete("/{todo_id}", status_code=204)
async def delete_todo(
    todo_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(_base_query(current_user.id).where(Todo.id == todo_id))
    todo = result.scalars().first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo.is_deleted = True
    await db.commit()
    return None
