"""
BibiGPT主应用
使用DeepSeek替代OpenAI GPT-3
"""
import os
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv

from app.gpt.gpt_service import gpt_service
from app.routers import video_router, gpt_router

# 加载环境变量
load_dotenv()

# 创建FastAPI应用
app = FastAPI(
    title="BibiGPT - DeepSeek版本",
    description="基于DeepSeek的视频内容分析和笔记生成工具",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 包含路由
app.include_router(video_router.router, prefix="/api/v1/video", tags=["video"])
app.include_router(gpt_router.router, prefix="/api/v1/gpt", tags=["gpt"])

# 静态文件服务
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "BibiGPT - DeepSeek版本",
        "version": "1.0.0",
        "provider": "DeepSeek",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy", "provider": "DeepSeek"}

if __name__ == "__main__":
    # 获取配置
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    debug = os.getenv("DEBUG", "True").lower() == "true"
    
    # 启动服务器
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info"
    )
