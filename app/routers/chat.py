from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.dependencies import get_account_repo, get_chat_log_repo
from app.model.account import AccountRepository
from app.model.chat import ChatLog
from app.model.chat_repository import ChatLogRepository
from app.services.deepseek_service import DeepSeekService

router = APIRouter(
    prefix="/chat",
    tags=["chat"],
    responses={404: {"description": "Not found"}}
)


class QuestionRequest(BaseModel):
    """用户提问请求模型"""
    user_id: int
    question: str


@router.post("/ask", summary="向AI提问")
async def ask_question(
        request: QuestionRequest,
        account_repo: AccountRepository = Depends(get_account_repo),
        chat_log_repo: ChatLogRepository = Depends(get_chat_log_repo)
):
    # 验证用户是否存在
    user = await account_repo.find_account_by_id(request.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    # 获取DeepSeek回答
    deepseek_service = DeepSeekService()
    answer = await deepseek_service.get_response(request.question)

    # 保存聊天日志
    log = ChatLog(
        user_id=request.user_id,
        question=request.question,
        answer=answer
    )
    await chat_log_repo.save_log(log)

    return {
        "user": user.nick,
        "question": request.question,
        "answer": answer,
        "timestamp": log.created_at
    }


@router.get("/logs/{user_id}", summary="获取用户聊天记录")
async def get_chat_logs(
        user_id: int,
        chat_log_repo: ChatLogRepository = Depends(get_chat_log_repo)
):
    """获取指定用户的所有聊天记录，按时间倒序排列"""
    return await chat_log_repo.get_user_logs(user_id)
