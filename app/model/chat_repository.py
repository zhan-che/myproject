from typing import List
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from app.model.chat import ChatLog

class ChatLogRepository:
    """聊天日志仓库，处理与数据库的交互"""
    def __init__(self, async_session: AsyncSession):
        self.async_session = async_session

    async def save_log(self, log: ChatLog) -> ChatLog:
        """保存聊天日志到数据库"""
        self.async_session.add(log)
        await self.async_session.commit()
        await self.async_session.refresh(log)
        return log

    async def get_user_logs(self, user_id: int) -> List[ChatLog]:
        """获取指定用户的所有聊天记录"""
        statement = select(ChatLog).where(ChatLog.user_id == user_id).order_by(ChatLog.created_at.desc())
        result = await self.async_session.exec(statement)
        return result.all()
