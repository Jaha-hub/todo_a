import os
from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker


engine = create_async_engine(
    os.getenv("ASYNC_DATABASE_URL")
)
async_session = async_sessionmaker(engine, expire_on_commit=False)