from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models import Todo


class TodoRepository:
    def __init__(self, session: AsyncSession):
        self.session = session


    async def create(
            self,
            name: str,
            description: str,
            deadline: datetime,
    ):
        todo = Todo(
            name=name,
            description=description,
            deadline=deadline,
        )
        self.session.add(todo)
        await self.session.flush()
        return todo

    async def update(
            self,
            todo: Todo,
            name: str,
            description: str,
            deadline: datetime,
            completed: bool,
    ):
        todo.name = name
        todo.description = description
        todo.deadline = deadline
        todo.completed = completed
        self.session.add(todo)
        await self.session.flush()
    async def delete(
            self,
            todo: Todo,
    ):
        await self.session.delete(todo)
        await self.session.flush()

    async def read(
            self,
            todo_id: int,
    ):
        stmt = select(Todo).where(
            Todo.id == todo_id
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def list(self):
        stmt = select(Todo)
        result = await self.session.execute(stmt)
        return result.scalars().all()
