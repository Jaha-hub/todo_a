from fastapi import HTTPException

from sqlalchemy.ext.asyncio import AsyncSession

from models import Todo
from repository import TodoRepository
from schemas import TodoCreate, TodoUpdate


class TodoManager:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repo = TodoRepository(session)

    async def create(
            self,
            request: TodoCreate,
    ):
        todo = await self.repo.create(
            **request.model_dump()
        )
        await self.session.commit()
        await self.session.refresh(todo)
        return todo


    async def update(
            self,
            todo: Todo,
            request: TodoUpdate,
    ):
        await self.repo.update(
            todo,
            **request.model_dump()
        )
        await self.session.commit()

    async def delete(
            self,
            todo: Todo
    ):
        await self.repo.delete(todo)
        await self.session.commit()

    async def read(
            self,
            todo_id:int,
    ):
        todo = self.repo.read(todo_id)
        if not todo:
            raise HTTPException(status_code=404)
        return todo
    async def list(
            self
    ):
        todos = await self.repo.list()
        return todos