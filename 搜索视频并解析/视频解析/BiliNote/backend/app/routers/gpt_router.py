"""
GPT相关路由
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from ..gpt.gpt_service import gpt_service

router = APIRouter()

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = 2000

class VideoAnalysisRequest(BaseModel):
    video_title: str
    video_description: str
    transcript: str
    language: Optional[str] = "zh"

class NotesRequest(BaseModel):
    content: str
    content_type: Optional[str] = "video"
    language: Optional[str] = "zh"

class TranslationRequest(BaseModel):
    content: str
    target_language: Optional[str] = "zh"

@router.post("/chat")
async def chat_completion(request: ChatRequest):
    """
    聊天完成接口
    """
    try:
        # 转换消息格式
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        
        # 调用GPT服务
        response = await gpt_service.chat_completion(
            messages=messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/video-analysis")
async def analyze_video_content(request: VideoAnalysisRequest):
    """
    视频内容分析接口
    """
    try:
        response = await gpt_service.generate_video_summary(
            video_title=request.video_title,
            video_description=request.video_description,
            transcript=request.transcript,
            language=request.language
        )
        
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-notes")
async def generate_notes(request: NotesRequest):
    """
    生成笔记接口
    """
    try:
        response = await gpt_service.generate_notes(
            content=request.content,
            content_type=request.content_type,
            language=request.language
        )
        
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/translate")
async def translate_content(request: TranslationRequest):
    """
    翻译内容接口
    """
    try:
        response = await gpt_service.translate_content(
            content=request.content,
            target_language=request.target_language
        )
        
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/models")
async def get_available_models():
    """
    获取可用的模型列表
    """
    return {
        "models": [
            {
                "id": "deepseek-chat",
                "name": "DeepSeek Chat",
                "provider": "DeepSeek",
                "description": "DeepSeek聊天模型"
            }
        ],
        "default_model": "deepseek-chat"
    }
