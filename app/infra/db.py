import logging

from sqlmodel import create_engine, Session

from sqlalchemy.orm import sessionmaker

from sqlmodel import SQLModel, create_engine
from sqlmodel.ext.asyncio.session import AsyncSession, create_async_engine
from sqlmodel.pool import StaticPool
import os
from dotenv import load_dotenv

load_dotenv()

# 加载数据库配置
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///./test.db")
ASYNC_DATABASE_URL = os.environ.get("ASYNC_DATABASE_URL", "sqlite+aiosqlite:///./test.db")

# 同步引擎
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}, poolclass=StaticPool
)

# 异步引擎
async_engine = create_async_engine(
    ASYNC_DATABASE_URL, connect_args={"check_same_thread": False}, poolclass=StaticPool
)

# 创建所有数据库表
def create_tables():
    # 导入所有模型以确保它们被注册
    from app.model.account import Account
    from app.model.chat import ChatLog  # 导入新增的聊天日志模型
    SQLModel.metadata.create_all(engine)

# 获取异步会话
async def get_async_session() -> AsyncSession:
    async with AsyncSession(async_engine) as session:
        yield session

logger = logging.getLogger(__name__)

load_dotenv()

DATABASE_URL = os.environ.get("DATABASE_URL")
ASYNC_DATABASE_URL = os.environ.get("ASYNC_DATABASE_URL")

# for SQLite only
# connect_args = {"check_same_thread": False}
connect_args = {}

# isolation_level="AUTOCOMMIT"
engine = create_engine(DATABASE_URL, echo=False, connect_args=connect_args)
async_engine = create_async_engine(
    ASYNC_DATABASE_URL, echo=False, future=True, connect_args=connect_args
)

logger.info(
    f"connected to database: {DATABASE_URL[ASYNC_DATABASE_URL.find('@') + 1 :]}"
)


def get_session():
    with Session(engine) as session:
        yield session


# noinspection PyTypeChecker
async def get_async_session() -> AsyncSession:
    async_session = sessionmaker(
        bind=async_engine, class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        yield session