from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from session import async_session

from manager import TodoManager
from models import Todo
from schemas import TodoUpdate, TodoCreate

app = FastAPI()

async def get_db():
    async with async_session() as session:
        yield session

async def get_todo_manager(
        session: AsyncSession = Depends(get_db),
):
    return TodoManager(session)

async def get_todo_or_404(
        todo_id: int,
        manager: TodoManager = Depends(get_todo_manager),
):
    todo = await manager.read(todo_id)
    return todo

@app.post(
    "/create_todo"
)
async def create(
        request: TodoCreate,
        manager: TodoManager = Depends(get_todo_manager),

):
    todo = await manager.create(request)
    return todo
@app.get(
    "/get_by_id"
)
async def get_by_id(
        todo: Todo = Depends(get_todo_or_404),
):
    return todo

@app.get(
    "/get_all"
)
async def get_all(
        manager: TodoManager = Depends(get_todo_manager),
):
    todos = await manager.list()
    return todos

@app.put(
    "/update"
)
async def update(
        request: TodoUpdate,
        todo: Todo = Depends(get_todo_or_404),
        manager: TodoManager = Depends(get_todo_manager),
):
    todo = await manager.update(
        todo,
        request
    )
    return todo


@app.delete(
    "/delete"
)
async def delete(
        todo: Todo = Depends(get_todo_or_404),
        manager: TodoManager = Depends(get_todo_manager),
):
    await manager.delete(todo)

