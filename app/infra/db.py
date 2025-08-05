import logging
from sqlmodel import SQLModel, create_engine, Session  # 新增Session导入
from sqlmodel.ext.asyncio.session import AsyncSession, create_async_engine
from sqlmodel.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# 加载数据库配置（PostgreSQL）
DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/chatdb")
ASYNC_DATABASE_URL = os.environ.get("ASYNC_DATABASE_URL", "postgresql+asyncpg://postgres:postgres@localhost:5432/chatdb")

# 同步引擎（PostgreSQL不需要check_same_thread）
engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True  # 增加连接检查
)

# 异步引擎
async_engine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=False,
    future=True,
    pool_pre_ping=True
)

# 创建所有数据库表
def create_tables():
    # 导入所有模型以确保它们被注册
    from app.model.account import Account
    from app.model.chat import ChatLog
    SQLModel.metadata.create_all(engine)
    logging.info("数据库表创建完成")

# 同步会话
def get_session():
    with Session(engine) as session:  # 现在Session已导入
        try:
            yield session
        finally:
            session.close()

# 异步会话
async def get_async_session() -> AsyncSession:
    async_session = sessionmaker(
        bind=async_engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False  # 关闭自动刷新
    )
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()

# 初始化日志
logger = logging.getLogger(__name__)
logger.info(f"已连接数据库: {DATABASE_URL.split('@')[-1]}")