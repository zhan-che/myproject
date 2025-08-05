
from fastapi import FastAPI
from app.routers import account, chat  # 导入新增的chat路由
from app.infra.db import create_tables

# 创建数据库表
create_tables()

app = FastAPI(
    title="用户管理与AI聊天系统",
    description="集成用户管理和DeepSeek AI聊天功能的API服务",
    version="1.0.0"
)

# 包含路由
app.include_router(account.router)
app.include_router(chat.router)  # 添加聊天路由

@app.get("/")
async def root():
    return {"message": "欢迎使用用户管理与AI聊天系统"}
