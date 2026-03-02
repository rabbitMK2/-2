"""
BiliNote - DeepSeek版本
基于DeepSeek的B站视频笔记生成工具
"""
import os
import uvicorn
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from dotenv import load_dotenv
from openai import OpenAI
from typing import Optional
import json
from advanced_bilibili_parser import advanced_bilibili_parser

# 加载环境变量
load_dotenv()

# 创建FastAPI应用
app = FastAPI(
    title="BiliNote - DeepSeek版本",
    description="基于DeepSeek的B站视频笔记生成工具",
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
        <title>BiliNote - DeepSeek版本</title>
        <meta charset="utf-8">
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #333; text-align: center; }
            .input-group { margin: 20px 0; }
            label { display: block; margin-bottom: 5px; font-weight: bold; }
            input, textarea { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 5px; }
            textarea { height: 100px; resize: vertical; }
            button { background: #ff6b6b; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; }
            button:hover { background: #ff5252; }
            .result { margin-top: 20px; padding: 20px; background: #f8f9fa; border-radius: 5px; }
            .loading { display: none; color: #ff6b6b; }
            .tabs { display: flex; margin-bottom: 20px; }
            .tab { padding: 10px 20px; background: #e9ecef; cursor: pointer; border-radius: 5px 5px 0 0; margin-right: 5px; }
            .tab.active { background: #ff6b6b; color: white; }
            .tab-content { display: none; }
            .tab-content.active { display: block; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📝 BiliNote - DeepSeek版本</h1>
            <p style="text-align: center; color: #666;">输入B站视频信息，AI将为您生成详细的学习笔记</p>
            
            <div class="tabs">
                <div class="tab active" onclick="switchTab('url')">🔗 视频链接</div>
                <div class="tab" onclick="switchTab('manual')">✏️ 手动输入</div>
            </div>
            
            <div id="url-tab" class="tab-content active">
                <div class="input-group">
                    <label>B站视频链接:</label>
                    <input type="url" id="videoUrl" placeholder="https://www.bilibili.com/video/BV..." />
                </div>
                <button onclick="analyzeFromUrl()">🔍 分析视频</button>
            </div>
            
            <div id="manual-tab" class="tab-content">
                <div class="input-group">
                    <label>视频标题:</label>
                    <input type="text" id="videoTitle" placeholder="输入视频标题" />
                </div>
                <div class="input-group">
                    <label>视频描述:</label>
                    <textarea id="videoDescription" placeholder="输入视频描述或简介"></textarea>
                </div>
                <div class="input-group">
                    <label>视频内容/转录:</label>
                    <textarea id="videoContent" placeholder="输入视频的主要内容或转录文本"></textarea>
                </div>
                <button onclick="analyzeFromManual()">📝 生成笔记</button>
            </div>
            
            <div class="loading" id="loading">
                <p>⏳ 正在生成笔记，请稍候...</p>
            </div>
            
            <div class="result" id="result" style="display: none;">
                <h3>📚 学习笔记</h3>
                <div id="noteContent"></div>
            </div>
        </div>

        <script>
            function switchTab(tabName) {
                // 隐藏所有标签页内容
                document.querySelectorAll('.tab-content').forEach(content => {
                    content.classList.remove('active');
                });
                document.querySelectorAll('.tab').forEach(tab => {
                    tab.classList.remove('active');
                });
                
                // 显示选中的标签页
                document.getElementById(tabName + '-tab').classList.add('active');
                event.target.classList.add('active');
            }
            
            async function analyzeFromUrl() {
                const url = document.getElementById('videoUrl').value;
                if (!url) {
                    alert('请输入B站视频链接！');
                    return;
                }
                
                document.getElementById('loading').style.display = 'block';
                document.getElementById('result').style.display = 'none';
                
                try {
                    const response = await fetch('/analyze-url', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({url: url})
                    });
                    
                    const result = await response.json();
                    displayResult(result);
                } catch (error) {
                    document.getElementById('loading').style.display = 'none';
                    alert('分析失败: ' + error.message);
                }
            }
            
            async function analyzeFromManual() {
                const title = document.getElementById('videoTitle').value;
                const description = document.getElementById('videoDescription').value;
                const content = document.getElementById('videoContent').value;
                
                if (!title || !content) {
                    alert('请至少填写视频标题和内容！');
                    return;
                }
                
                document.getElementById('loading').style.display = 'block';
                document.getElementById('result').style.display = 'none';
                
                try {
                    const response = await fetch('/analyze-manual', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({
                            title: title,
                            description: description,
                            content: content
                        })
                    });
                    
                    const result = await response.json();
                    displayResult(result);
                } catch (error) {
                    document.getElementById('loading').style.display = 'none';
                    alert('分析失败: ' + error.message);
                }
            }
            
            function displayResult(result) {
                document.getElementById('loading').style.display = 'none';
                document.getElementById('result').style.display = 'block';
                
                let videoInfoHtml = '';
                if (result.video_info) {
                    videoInfoHtml = `
                        <h4>📺 视频信息</h4>
                        <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                            <p><strong>标题:</strong> ${result.video_info.title || '未知'}</p>
                            <p><strong>UP主:</strong> ${result.video_info.owner || '未知'}</p>
                            <p><strong>分区:</strong> ${result.video_info.tname || '未知'}</p>
                            <p><strong>时长:</strong> ${Math.floor(result.video_info.duration / 60)}分${result.video_info.duration % 60}秒</p>
                            <p><strong>播放量:</strong> ${result.video_info.view_count ? result.video_info.view_count.toLocaleString() : '未知'}</p>
                            <p><strong>标签:</strong> ${result.video_info.tags ? result.video_info.tags.join(', ') : '无'}</p>
                        </div>
                    `;
                }
                
                let keyPointsHtml = '';
                if (result.key_points && Array.isArray(result.key_points)) {
                    keyPointsHtml = result.key_points.map(point => `• ${point}`).join('<br>');
                } else if (result.key_points) {
                    keyPointsHtml = result.key_points;
                } else {
                    keyPointsHtml = '暂无要点';
                }
                
                document.getElementById('noteContent').innerHTML = `
                    ${videoInfoHtml}
                    
                    <h4>📖 笔记摘要</h4>
                    <p>${result.summary || '暂无摘要'}</p>
                    
                    <h4>🎯 学习要点</h4>
                    <p>${keyPointsHtml}</p>
                    
                    <h4>📝 详细笔记</h4>
                    <div style="white-space: pre-wrap; line-height: 1.6;">${result.notes || '暂无详细笔记'}</div>
                    
                    <h4>🤖 使用模型</h4>
                    <p>${result.model || 'DeepSeek'}</p>
                `;
            }
        </script>
    </body>
    </html>
    """

@app.post("/analyze-url")
async def analyze_from_url(data: dict):
    """从URL分析视频"""
    try:
        url = data.get("url", "")
        
        # 使用高级B站解析器获取真实视频信息
        print(f"正在解析B站视频: {url}")
        video_info = advanced_bilibili_parser.get_video_info(url)
        
        if "error" in video_info:
            # 如果解析失败，提供手动输入选项
            error_msg = video_info["error"]
            return {
                "url": url,
                "error": error_msg,
                "summary": "视频解析失败",
                "key_points": [
                    "• 短链接解析失败",
                    "• 请尝试使用完整的B站视频链接",
                    "• 或者使用手动输入功能"
                ],
                "notes": f"""
视频解析失败: {error_msg}

建议解决方案：
1. 使用完整的B站视频链接（如：https://www.bilibili.com/video/BV1xx411c7mu）
2. 使用手动输入功能，直接输入视频标题和内容
3. 检查网络连接是否正常

如果问题持续存在，请尝试其他视频链接。
                """.strip(),
                "model": "deepseek-chat",
                "provider": "DeepSeek"
            }
        
        # 分析视频内容
        content_analysis = advanced_bilibili_parser.analyze_video_content(video_info)
        
        # 构建详细的提示词，包含真实的视频信息
        analysis_prompt = f"""
        请为以下B站视频生成详细的学习笔记：
        
        视频信息：
        - 标题: {video_info.get('title', '')}
        - UP主: {video_info.get('owner', '')}
        - 分区: {video_info.get('tname', '')}
        - 时长: {video_info.get('duration', 0)}秒
        - 播放量: {video_info.get('view_count', 0):,}
        - 点赞数: {video_info.get('like_count', 0):,}
        - 描述: {video_info.get('description', '')[:500]}...
        - 标签: {', '.join(video_info.get('tags', [])[:10])}
        - 内容类型: {content_analysis['content_type']}
        - 难度等级: {content_analysis['difficulty_level']}
        - 目标受众: {content_analysis['target_audience']}
        
        请基于以上真实信息生成：
        1. 视频内容摘要（基于标题、描述和标签）
        2. 主要学习要点（基于视频内容分析）
        3. 详细的学习笔记（结构化整理）
        4. 学习建议（基于难度等级和目标受众）
        
        请用中文回答，格式清晰，便于学习。确保内容与视频实际内容相关。
        """
        
        try:
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是一个专业的学习助手，擅长基于真实视频信息生成高质量的学习笔记。请确保分析结果与视频实际内容高度相关。"},
                    {"role": "user", "content": analysis_prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            analysis = response.choices[0].message.content
        except Exception as e:
            analysis = f"DeepSeek API调用失败: {str(e)}"
        
        return {
            "url": url,
            "video_info": {
                "title": video_info.get('title', ''),
                "owner": video_info.get('owner', ''),
                "duration": video_info.get('duration', 0),
                "view_count": video_info.get('view_count', 0),
                "tname": video_info.get('tname', ''),
                "tags": video_info.get('tags', [])[:10]
            },
            "content_analysis": content_analysis,
            "summary": content_analysis['summary'],
            "key_points": content_analysis['key_points'],
            "notes": analysis,
            "model": "deepseek-chat",
            "provider": "DeepSeek"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze-manual")
async def analyze_from_manual(data: dict):
    """从手动输入分析视频"""
    try:
        title = data.get("title", "")
        description = data.get("description", "")
        content = data.get("content", "")
        
        analysis_prompt = f"""
        请为以下视频内容生成学习笔记：
        
        标题: {title}
        描述: {description}
        内容: {content}
        
        请提供：
        1. 视频内容摘要
        2. 主要学习要点
        3. 详细的学习笔记
        4. 学习建议
        
        请用中文回答，格式清晰，便于学习。
        """
        
        try:
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是一个专业的学习助手，擅长为视频内容生成高质量的学习笔记。"},
                    {"role": "user", "content": analysis_prompt}
                ],
                temperature=0.7,
                max_tokens=1500
            )
            
            analysis = response.choices[0].message.content
        except Exception as e:
            analysis = f"DeepSeek API调用失败: {str(e)}"
        
        return {
            "title": title,
            "summary": f"基于视频《{title}》的分析结果",
            "key_points": "• 视频内容已分析\n• 生成了学习要点\n• 提供了详细笔记",
            "notes": analysis,
            "model": "deepseek-chat",
            "provider": "DeepSeek"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy", "provider": "DeepSeek"}

if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8002))  # 使用不同端口避免冲突
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )
