import pytest_asyncio
from sqlalchemy.orm.session import sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession

from app.infra.db import async_engine
from app.model.account import AccountRepository


@pytest_asyncio.fixture(scope="function")
async def account_repo() -> AccountRepository:
    session = sessionmaker(async_engine, class_=AsyncSession, expire_on_commit=False)
    async with session() as async_session:
        yield AccountRepository(async_session)
