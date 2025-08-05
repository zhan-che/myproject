from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel  # 新增导入
from app.dependencies import get_account_repo
from app.model.account import Account, AccountRepository
from app.infra import redis  # 确保redis导入正确

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

# 新增：定义用户创建请求模型
class UserCreate(BaseModel):
    username: str
    password: str

# 在create_user接口中添加计数逻辑
@router.post("")
async def create_user(user: UserCreate, account_repo: AccountRepository = Depends(get_account_repo)) -> Account:
    # 检查用户名是否已存在
    existing = await account_repo.find_account_by_nick(user.username)
    if existing:
        raise HTTPException(status_code=400, detail="用户名已存在")

    account = Account(
        nick=user.username,
        password=user.password  # 注意：实际应用需要加密存储（如使用bcrypt）
    )
    account = await account_repo.save(account)

    # 增加用户计数
    await redis.incr("users_count")
    return account


# 修改用户计数接口为异步
@router.get("/ops/count")
async def user_count() -> int:
    count = await redis.get("users_count")
    return int(count) if count else 0