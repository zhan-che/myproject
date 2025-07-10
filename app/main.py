from fastapi import FastAPI
from app.routers import users
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

# 包含用户路由
app.include_router(users.router)


# 根路径测试
@app.get("/")
def read_root():
    return {"message": "用户管理 API"}
