import logging
import os

from dotenv import load_dotenv
from sqlmodel import create_engine, Session
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession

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