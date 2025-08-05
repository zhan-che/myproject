
from fastapi import Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from app.infra.db import get_async_session
from app.model.account import AccountRepository
from app.model.chat_repository import ChatLogRepository


async def get_account_repo(
        async_session: AsyncSession = Depends(get_async_session),
) -> AccountRepository:
    return AccountRepository(async_session=async_session)


async def get_chat_log_repo(
        async_session: AsyncSession = Depends(get_async_session),
) -> ChatLogRepository:
    return ChatLogRepository(async_session=async_session)
