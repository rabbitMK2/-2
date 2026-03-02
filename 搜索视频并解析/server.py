#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
视频搜索与解析整合服务
"""
import asyncio
import json
import sys
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import requests
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# 添加项目路径
sys.path.append(os.path.join(os.path.dirname(__file__), '媒体信息搜索', 'bilibili-api-python'))
sys.path.append(os.path.join(os.path.dirname(__file__), '视频解析', 'BiliNote-original'))

try:
    from bilibili_api import search
    BILIBILI_API_AVAILABLE = True
    print("✓ bilibili-api加载成功")
except ImportError as e:
    BILIBILI_API_AVAILABLE = False
    print(f"✗ bilibili-api加载失败: {e}")

try:
    from advanced_bilibili_parser import advanced_bilibili_parser
    PARSER_AVAILABLE = True
    print("✓ 视频解析器加载成功")
except Exception as e:
    PARSER_AVAILABLE = False
    print(f"✗ 视频解析器加载失败: {e}")

# 配置DeepSeek客户端
try:
    client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY", "sk-db0198a49d524deb855f3ba7232f5217"),
        base_url=os.getenv("OPENAI_API_BASE", "https://api.deepseek.com/v1")
    )
    AI_AVAILABLE = True
    print("✓ AI客户端初始化成功")
except Exception as e:
    AI_AVAILABLE = False
    print(f"✗ AI客户端初始化失败: {e}")

print(f"\n状态: 搜索={BILIBILI_API_AVAILABLE}, 解析={PARSER_AVAILABLE}, AI={AI_AVAILABLE}\n")

class IntegratedHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/':
            self.serve_html()
        else:
            self.send_error(404)
    
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            data = json.loads(post_data.decode('utf-8'))
        except:
            self.send_error(400, "Invalid JSON")
            return
        
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/api/search':
            self.handle_search(data)
        elif path == '/api/analyze':
            self.handle_analyze(data)
        else:
            self.send_error(404)
    
    def serve_html(self):
        try:
            with open('整合页面.html', 'r', encoding='utf-8') as f:
                content = f.read()
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error(404, "HTML file not found")
    
    def handle_search(self, data):
        keyword = data.get('keyword', '')
        count = data.get('count', 10)
        
        if not keyword:
            self.send_json_response({'error': '缺少搜索关键词'}, 400)
            return
        
        try:
            if BILIBILI_API_AVAILABLE:
                results = asyncio.run(self.search_videos_real(keyword, count))
            else:
                results = self.search_videos_mock(keyword, count)
            
            self.send_json_response({'results': results, 'count': len(results)})
        except Exception as e:
            self.send_json_response({'error': f'搜索失败: {str(e)}'}, 500)
    
    def handle_analyze(self, data):
        videos = data.get('videos', [])
        
        if not videos:
            self.send_json_response({'error': '缺少视频列表'}, 400)
            return
        
        try:
            results = []
            for video in videos:
                bvid = video.get('bvid', '')
                url = video.get('url', '')
                
                # 调用BiliNote服务进行解析
                analysis = self.analyze_video(bvid, url)
                results.append({
                    'bvid': bvid,
                    'analysis': analysis
                })
            
            self.send_json_response({'results': results})
        except Exception as e:
            self.send_json_response({'error': f'解析失败: {str(e)}'}, 500)
    
    async def search_videos_real(self, keyword, count):
        try:
            search_result = await search.search_by_type(
                keyword=keyword,
                search_type=search.SearchObjectType.VIDEO,
                page=1
            )
            
            videos = []
            for item in search_result.get('result', [])[:count]:
                bvid = item.get('bvid', '')
                videos.append({
                    'bvid': bvid,
                    'title': item.get('title', ''),
                    'author': item.get('author', ''),
                    'description': item.get('description', ''),
                    'duration': item.get('duration', ''),
                    'playCount': item.get('play', 0),
                    'pic': item.get('pic', ''),
                    'url': f'https://www.bilibili.com/video/{bvid}'
                })
            
            return videos
        except Exception as e:
            print(f"搜索失败: {e}")
            return self.search_videos_mock(keyword, count)
    
    def search_videos_mock(self, keyword, count):
        import random
        videos = []
        
        for i in range(min(count, 10)):
            videos.append({
                'bvid': f'BV1xx411c7m{chr(65 + i)}',
                'title': f'{keyword} - 教程第{i+1}集',
                'author': f'UP主{i+1}',
                'description': f'这是关于{keyword}的第{i+1}个教程视频',
                'duration': f'{random.randint(5, 30)}:{random.randint(10, 59):02d}',
                'playCount': random.randint(10000, 100000),
                'pic': f'https://via.placeholder.com/300x200?text=Video+{i+1}',
                'url': f'https://www.bilibili.com/video/BV1xx411c7m{chr(65 + i)}'
            })
        
        return videos
    
    def analyze_video(self, bvid, url):
        """解析视频内容"""
        try:
            if not PARSER_AVAILABLE:
                return self.mock_analysis(bvid, '视频解析器未加载')
            
            # 使用advanced_bilibili_parser获取视频信息
            print(f"正在解析视频: {url}")
            video_info = advanced_bilibili_parser.get_video_info(url)
            
            if "error" in video_info:
                return self.mock_analysis(bvid, f'视频信息获取失败: {video_info["error"]}')
            
            # 分析视频内容
            content_analysis = advanced_bilibili_parser.analyze_video_content(video_info)
            
            # 使用AI生成详细笔记
            if AI_AVAILABLE:
                ai_notes = self.generate_ai_notes(video_info, content_analysis)
            else:
                ai_notes = "AI服务未配置"
            
            return {
                'summary': content_analysis['summary'],
                'key_points': content_analysis['key_points'],
                'notes': ai_notes,
                'video_info': {
                    'title': video_info.get('title', ''),
                    'owner': video_info.get('owner', ''),
                    'duration': video_info.get('duration', 0),
                    'view_count': video_info.get('view_count', 0),
                    'tags': video_info.get('tags', [])[:5]
                },
                'provider': 'DeepSeek' if AI_AVAILABLE else 'Local',
                'status': 'success'
            }
        except Exception as e:
            print(f"解析失败: {e}")
            return self.mock_analysis(bvid, str(e))
    
    def generate_ai_notes(self, video_info, content_analysis):
        """使用AI生成详细笔记"""
        try:
            prompt = f"""
请为以下B站视频生成详细的学习笔记：

视频信息：
- 标题: {video_info.get('title', '')}
- UP主: {video_info.get('owner', '')}
- 分区: {video_info.get('tname', '')}
- 时长: {video_info.get('duration', 0)}秒
- 播放量: {video_info.get('view_count', 0):,}
- 点赞数: {video_info.get('like_count', 0):,}
- 描述: {video_info.get('description', '')[:500]}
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
            
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是一个专业的学习助手，擅长生成简洁的学习笔记。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            return response.choices[0].message.content
        except Exception as e:
            return f"AI生成失败: {str(e)}"
    
    def mock_analysis(self, bvid, reason=''):
        """模拟视频解析结果"""
        return {
            'summary': f'视频 {bvid} 的基本信息已获取',
            'key_points': ['• 视频解析功能需要配置', '• 请检查依赖是否安装', '• 或查看错误信息'],
            'notes': f'解析失败原因: {reason}\n\n请确保：\n1. 已安装所需依赖\n2. 网络连接正常\n3. API密钥配置正确',
            'provider': 'Mock',
            'status': f'显示模拟数据 - {reason}'
        }
    
    def send_json_response(self, data, status_code=200):
        self.send_response(status_code)
        self.send_header('Content-type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        response_data = json.dumps(data, ensure_ascii=False, indent=2)
        self.wfile.write(response_data.encode('utf-8'))
    
    def log_message(self, format, *args):
        print(f"[{self.date_time_string()}] {format % args}")

def start_server(port=9000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, IntegratedHandler)
    
    print("=" * 60)
    print("服务启动成功!")
    print("=" * 60)
    print(f"访问地址: http://localhost:{port}")
    print("按 Ctrl+C 停止服务器")
    print("=" * 60)
    
    # 自动打开浏览器
    import webbrowser
    import threading
    def open_browser():
        import time
        time.sleep(1)
        webbrowser.open(f'http://localhost:{port}')
    threading.Thread(target=open_browser, daemon=True).start()
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n服务器已停止")
        httpd.shutdown()

if __name__ == "__main__":
    start_server()
