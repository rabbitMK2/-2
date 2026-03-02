"""
Video Analyzer - DeepSeek版本
基于DeepSeek的视频分析工具
"""
import os
import uvicorn
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from dotenv import load_dotenv
from openai import OpenAI
from typing import Optional
import base64
import io
from PIL import Image
import cv2
import numpy as np
from video_analyzer import video_analyzer
import tempfile
import os

# 加载环境变量
load_dotenv()

# 创建FastAPI应用
app = FastAPI(
    title="Video Analyzer - DeepSeek版本",
    description="基于DeepSeek的视频内容分析工具",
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

# 配置DeepSeek客户端
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY", "sk-db0198a49d524deb855f3ba7232f5217"),
    base_url=os.getenv("OPENAI_API_BASE", "https://api.deepseek.com/v1")
)

@app.get("/", response_class=HTMLResponse)
async def root():
    """主页面"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Video Analyzer - DeepSeek版本</title>
        <meta charset="utf-8">
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #333; text-align: center; }
            .upload-area { border: 2px dashed #ccc; padding: 40px; text-align: center; margin: 20px 0; border-radius: 10px; }
            .upload-area:hover { border-color: #007bff; }
            input[type="file"] { margin: 10px 0; }
            button { background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; }
            button:hover { background: #0056b3; }
            .result { margin-top: 20px; padding: 20px; background: #f8f9fa; border-radius: 5px; }
            .loading { display: none; color: #007bff; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎥 Video Analyzer - DeepSeek版本</h1>
            <p style="text-align: center; color: #666;">上传视频文件，AI将为您分析视频内容并生成详细报告</p>
            
            <div class="upload-area">
                <h3>📁 选择视频文件</h3>
                <input type="file" id="videoFile" accept="video/*" />
                <br><br>
                <button onclick="analyzeVideo()">🔍 开始分析</button>
            </div>
            
            <div class="loading" id="loading">
                <p>⏳ 正在分析视频，请稍候...</p>
            </div>
            
            <div class="result" id="result" style="display: none;">
                <h3>📊 分析结果</h3>
                <div id="analysisContent"></div>
            </div>
        </div>

        <script>
            async function analyzeVideo() {
                const fileInput = document.getElementById('videoFile');
                const file = fileInput.files[0];
                
                if (!file) {
                    alert('请先选择一个视频文件！');
                    return;
                }
                
                document.getElementById('loading').style.display = 'block';
                document.getElementById('result').style.display = 'none';
                
                const formData = new FormData();
                formData.append('file', file);
                
                try {
                    const response = await fetch('/analyze', {
                        method: 'POST',
                        body: formData
                    });
                    
                    const result = await response.json();
                    
                    document.getElementById('loading').style.display = 'none';
                    document.getElementById('result').style.display = 'block';
                    document.getElementById('analysisContent').innerHTML = `
                        <h4>📝 视频摘要</h4>
                        <p>${result.summary || '暂无摘要'}</p>
                        
                        <h4>🎯 关键信息</h4>
                        <p>${result.key_points || '暂无关键信息'}</p>
                        
                        <h4>📈 分析详情</h4>
                        <p>${result.details || '暂无详细信息'}</p>
                        
                        <h4>🤖 使用模型</h4>
                        <p>${result.model || 'DeepSeek'}</p>
                    `;
                } catch (error) {
                    document.getElementById('loading').style.display = 'none';
                    alert('分析失败: ' + error.message);
                }
            }
        </script>
    </body>
    </html>
    """

@app.post("/analyze")
async def analyze_video(file: UploadFile = File(...)):
    """分析视频文件"""
    try:
        # 读取视频文件
        content = await file.read()
        
        # 保存视频文件到临时位置
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
            temp_file.write(content)
            temp_video_path = temp_file.name
        
        try:
            # 使用视频分析器进行真实分析
            print(f"正在分析视频: {file.filename}")
            video_analysis = video_analyzer.analyze_video_content(temp_video_path)
            
            if "error" in video_analysis:
                return {
                    "filename": file.filename,
                    "file_size": len(content),
                    "error": video_analysis["error"],
                    "summary": "视频分析失败",
                    "key_points": [],
                    "details": video_analysis["error"],
                    "model": "deepseek-chat",
                    "provider": "DeepSeek"
                }
            
            # 构建详细的提示词，包含真实的视频分析结果
            analysis_prompt = f"""
            请基于以下真实的视频分析结果，生成详细的视频内容报告：
            
            视频基本信息：
            - 文件名: {file.filename}
            - 文件大小: {len(content)} bytes
            - 时长: {video_analysis['video_info']['duration']:.2f}秒
            - 帧率: {video_analysis['video_info']['fps']:.2f} FPS
            - 分辨率: {video_analysis['video_info']['resolution']}
            - 总帧数: {video_analysis['video_info']['frame_count']}
            
            视频内容分析：
            - 平均亮度: {video_analysis['content_analysis']['average_brightness']:.2f}
            - 亮度变化: {video_analysis['content_analysis']['brightness_variance']:.2f}
            - 颜色多样性: {video_analysis['content_analysis']['color_diversity']}种主要颜色
            - 关键特征: {', '.join(video_analysis['key_features'])}
            
            请基于以上真实数据提供：
            1. 视频内容类型和主题分析
            2. 视频质量评估
            3. 技术特征分析
            4. 适合的观众群体建议
            5. 视频制作建议
            
            请确保分析结果与视频实际特征高度相关。
            """
            
            try:
                response = client.chat.completions.create(
                    model="deepseek-chat",
                    messages=[
                        {"role": "system", "content": "你是一个专业的视频内容分析师，擅长基于真实视频数据生成详细的分析报告。"},
                        {"role": "user", "content": analysis_prompt}
                    ],
                    temperature=0.7,
                    max_tokens=2000
                )
                
                analysis = response.choices[0].message.content
            except Exception as e:
                analysis = f"DeepSeek API调用失败: {str(e)}"
            
            return {
                "filename": file.filename,
                "file_size": len(content),
                "video_info": video_analysis['video_info'],
                "content_analysis": video_analysis['content_analysis'],
                "key_features": video_analysis['key_features'],
                "summary": video_analysis['summary'],
                "key_points": video_analysis['key_features'],
                "details": analysis,
                "model": "deepseek-chat",
                "provider": "DeepSeek"
            }
            
        finally:
            # 清理临时文件
            if os.path.exists(temp_video_path):
                os.unlink(temp_video_path)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy", "provider": "DeepSeek"}

if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8001))  # 使用不同端口避免冲突
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )
