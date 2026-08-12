from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from core.config import database_setting
from fastapi import Depends
from typing import Annotated

engine = create_async_engine(database_setting.DATABASE_URL.get_secret_value(), echo=True, future=True) # for production delete future and echo

SessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_db():
    async with SessionLocal() as session:
        yield session

DB_Session = Annotated[AsyncSession, Depends(get_db)]