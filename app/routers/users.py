from typing import Optional

from fastapi import APIRouter, Depends
from psycopg import Connection
from pydantic import BaseModel
from watchfiles import awatch

from app.dependencies import get_account_repo
from app.infra import redis
from app.model.account import AccountRepository, Account

router = APIRouter(
    prefix="/users",
    tags=["users"]
)


# Pydantic 模型：用于验证输入和格式化输出
class UserCreate(BaseModel):
    username: str
    password: str


@router.post("")
async def create_user(user: UserCreate, account_repo: AccountRepository = Depends(get_account_repo)) -> Account:
    account = Account(
        nick=user.username,
        password=user.password
    )
    account = await account_repo.save(account)
    return account


@router.get("")
async def get_all_users(account_repo: AccountRepository = Depends(get_account_repo)) -> list[Account]:
    return await account_repo.list_accounts()


@router.get("/{user_id}")
async def user_detail(
        user_id: int,
        account_repo: AccountRepository = Depends(get_account_repo)
) -> Optional[Account]:
    return await account_repo.find_account_by_id(user_id)


@router.get("/ops/count")
async def user_count()->int:
    return int(redis.get("users_count"))
