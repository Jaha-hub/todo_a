from datetime import datetime

from pydantic import BaseModel, Field


class TodoBase(BaseModel):
    name: str = Field(min_length=1, max_length=512)
    description: str = Field(min_length=1, max_length=2048)
    deadline: datetime

class TodoCreate(TodoBase):
    pass

class TodoUpdate(TodoBase):
    completed: bool

class TodoRead(TodoBase):
    completed: bool
    id : int