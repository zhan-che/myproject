from typing import Optional
from datetime import datetime
from sqlmodel import Field, SQLModel

class ChatLog(SQLModel, table=True):
    """聊天日志模型，记录用户提问和AI回答"""
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(description="提问用户ID")
    question: str = Field(description="用户问题内容")
    answer: str = Field(description="AI给出的回答")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="提问时间")
