import pytest_asyncio
from sqlalchemy.orm.session import sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession

from app.infra.db import async_engine
from app.model.account import AccountRepository


@pytest_asyncio.fixture(scope="function")
async def account_repo() -> AccountRepository:
    # 创建测试会话工厂
    session_factory = sessionmaker(
        async_engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False
    )
    async with session_factory() as session:
        # 测试前创建事务
        async with session.begin():
            yield AccountRepository(session)
        # 测试后回滚事务，避免污染数据库
        await session.rollback()