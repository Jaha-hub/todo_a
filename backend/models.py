from sqlalchemy import Column, String, Integer, Boolean, DateTime
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Todo(Base):
    __tablename__ = 'todos'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(512), nullable=False)
    description = Column(String(2048), nullable=False)
    completed = Column(Boolean, nullable=False, default=False)
    deadline = Column(DateTime, nullable=False)