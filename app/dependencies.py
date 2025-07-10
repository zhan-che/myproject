from fastapi import Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from app.infra.db import get_async_session
from app.model.account import AccountRepository


async def get_account_repo(
        async_session: AsyncSession = Depends(get_async_session),
) -> AccountRepository:
    return AccountRepository(async_session=async_session)
