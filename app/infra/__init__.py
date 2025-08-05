import aioredis  # 替换为异步Redis库

# 初始化异步Redis客户端
redis = aioredis.from_url(
    "redis://localhost:6379",
    db=0,
    encoding="utf-8",
    decode_responses=True
)