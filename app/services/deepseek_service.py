import os
import asyncio  # 新增：用于异步包装同步调用
from deepseek import DeepSeek
from dotenv import load_dotenv

load_dotenv()

class DeepSeekService:
    """DeepSeek API服务，处理与DeepSeek的交互"""
    def __init__(self):
        self.api_key = os.environ.get("DEEPSEEK_API_KEY")
        if not self.api_key:
            raise ValueError("请在环境变量中设置DEEPSEEK_API_KEY")
        self.client = DeepSeek(api_key=self.api_key)

    async def get_response(self, question: str) -> str:
        """向DeepSeek发送问题并获取回答（处理同步客户端的异步兼容）"""
        try:
            # 如果客户端是同步的，使用事件循环包装同步调用
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                None,  # 使用默认线程池
                lambda: self.client.chat.completions.create(
                    model="deepseek-chat",
                    messages=[{"role": "user", "content": question}]
                )
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"获取回答失败: {str(e)}"