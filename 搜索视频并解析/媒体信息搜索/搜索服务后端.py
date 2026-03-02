#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
B站视频搜索服务后端
为前端页面提供API接口
"""

import asyncio
import json
import sys
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import threading
import webbrowser

# 添加项目路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'bilibili-api-python'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'bilibili-parse'))

try:
    from bilibili_api import search, video
    from bilibili_parse import BilibiliParser
    BILIBILI_API_AVAILABLE = True
except ImportError:
    BILIBILI_API_AVAILABLE = False
    print("警告: bilibili-api-python 库未安装，将使用模拟数据")

class SearchAPIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """处理GET请求"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        query_params = parse_qs(parsed_path.query)
        
        if path == '/':
            self.serve_html()
        elif path == '/api/search':
            self.handle_search(query_params)
        elif path == '/api/parse':
            self.handle_parse(query_params)
        else:
            self.send_error(404, "Not Found")
    
    def do_POST(self):
        """处理POST请求"""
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
            self.handle_search_post(data)
        elif path == '/api/parse':
            self.handle_parse_post(data)
        else:
            self.send_error(404, "Not Found")
    
    def serve_html(self):
        """提供HTML页面"""
        try:
            with open('视频搜索管理页面.html', 'r', encoding='utf-8') as f:
                content = f.read()
            
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_error(404, "HTML file not found")
    
    def handle_search(self, params):
        """处理搜索请求"""
        keyword = params.get('keyword', [''])[0]
        count = int(params.get('count', ['10'])[0])
        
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
    
    def handle_search_post(self, data):
        """处理POST搜索请求"""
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
    
    def handle_parse(self, params):
        """处理BV号解析请求"""
        bvid = params.get('bvid', [''])[0]
        
        if not bvid:
            self.send_json_response({'error': '缺少BV号'}, 400)
            return
        
        try:
            if BILIBILI_API_AVAILABLE:
                result = asyncio.run(self.parse_bv_real(bvid))
            else:
                result = self.parse_bv_mock(bvid)
            
            self.send_json_response({'result': result})
        except Exception as e:
            self.send_json_response({'error': f'解析失败: {str(e)}'}, 500)
    
    def handle_parse_post(self, data):
        """处理POST BV号解析请求"""
        bvid = data.get('bvid', '')
        
        if not bvid:
            self.send_json_response({'error': '缺少BV号'}, 400)
            return
        
        try:
            if BILIBILI_API_AVAILABLE:
                result = asyncio.run(self.parse_bv_real(bvid))
            else:
                result = self.parse_bv_mock(bvid)
            
            self.send_json_response({'result': result})
        except Exception as e:
            self.send_json_response({'error': f'解析失败: {str(e)}'}, 500)
    
    async def search_videos_real(self, keyword, count):
        """真实的视频搜索"""
        try:
            search_result = await search.search_by_type(
                keyword=keyword,
                search_type=search.SearchObjectType.VIDEO,
                page=1
            )
            
            videos = []
            for item in search_result.get('result', [])[:count]:
                bvid = item.get('bvid', '')
                video_info = {
                    'bvid': bvid,
                    'title': item.get('title', ''),
                    'author': item.get('author', ''),
                    'description': item.get('description', ''),
                    'duration': item.get('duration', ''),
                    'playCount': item.get('play', 0),
                    'likeCount': item.get('like', 0),
                    'coinCount': item.get('coin', 0),
                    'favoriteCount': item.get('favorite', 0),
                    'shareCount': item.get('share', 0),
                    'replyCount': item.get('reply', 0),
                    'pic': item.get('pic', ''),
                    'pubdate': item.get('pubdate', 0),
                    'tag': item.get('tag', ''),
                    'tname': item.get('tname', ''),
                    'url': f'https://www.bilibili.com/video/{bvid}'
                }
                videos.append(video_info)
            
            return videos
        except Exception as e:
            print(f"真实搜索失败: {e}")
            return self.search_videos_mock(keyword, count)
    
    def search_videos_mock(self, keyword, count):
        """模拟视频搜索"""
        import random
        videos = []
        
        for i in range(min(count, 20)):
            videos.append({
                'bvid': f'BV1xx411c7m{chr(65 + i)}',
                'title': f'{keyword} - 教程第{i+1}集',
                'author': f'UP主{i+1}',
                'description': f'这是关于{keyword}的第{i+1}个教程视频，内容精彩，值得观看。',
                'duration': f'{random.randint(5, 30)}:{random.randint(10, 59):02d}',
                'playCount': random.randint(10000, 100000),
                'likeCount': random.randint(1000, 10000),
                'coinCount': random.randint(100, 1000),
                'favoriteCount': random.randint(500, 5000),
                'shareCount': random.randint(100, 1000),
                'replyCount': random.randint(100, 1000),
                'pic': f'https://via.placeholder.com/300x200?text=Video+{i+1}',
                'pubdate': 1640995200 + random.randint(0, 86400 * 30),
                'tag': f'教程,{keyword}',
                'tname': '科技',
                'url': f'https://www.bilibili.com/video/BV1xx411c7m{chr(65 + i)}'
            })
        
        return videos
    
    async def parse_bv_real(self, bvid):
        """真实的BV号解析"""
        try:
            parser = BilibiliParser()
            result = parser.get_video_info(bvid)
            
            if result:
                return {
                    'bvid': bvid,
                    'title': result.get('title', ''),
                    'author': result.get('author', ''),
                    'description': result.get('description', ''),
                    'duration': result.get('duration', ''),
                    'playCount': result.get('play_count', 0),
                    'likeCount': result.get('like_count', 0),
                    'coinCount': result.get('coin_count', 0),
                    'favoriteCount': result.get('favorite_count', 0),
                    'shareCount': result.get('share_count', 0),
                    'replyCount': result.get('reply_count', 0),
                    'pic': result.get('pic', ''),
                    'pubdate': result.get('pubdate', 0),
                    'tname': result.get('tname', ''),
                    'url': result.get('url', f'https://www.bilibili.com/video/{bvid}'),
                    'status': 'success'
                }
            else:
                return self.parse_bv_mock(bvid)
        except Exception as e:
            print(f"真实解析失败: {e}")
            return self.parse_bv_mock(bvid)
    
    def parse_bv_mock(self, bvid):
        """模拟BV号解析"""
        import random
        return {
            'bvid': bvid,
            'title': f'示例视频 - {bvid}',
            'author': '示例UP主',
            'description': '这是一个示例视频的描述信息，展示了BV号解析功能。',
            'duration': '15:30',
            'playCount': random.randint(10000, 100000),
            'likeCount': random.randint(1000, 10000),
            'coinCount': random.randint(100, 1000),
            'favoriteCount': random.randint(500, 5000),
            'shareCount': random.randint(100, 1000),
            'replyCount': random.randint(100, 1000),
            'pic': 'https://via.placeholder.com/300x200?text=Video+Thumbnail',
            'pubdate': 1640995200,
            'tname': '科技',
            'url': f'https://www.bilibili.com/video/{bvid}',
            'status': 'success'
        }
    
    def send_json_response(self, data, status_code=200):
        """发送JSON响应"""
        self.send_response(status_code)
        self.send_header('Content-type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        response_data = json.dumps(data, ensure_ascii=False, indent=2)
        self.wfile.write(response_data.encode('utf-8'))
    
    def log_message(self, format, *args):
        """自定义日志格式"""
        print(f"[{self.date_time_string()}] {format % args}")

def start_server(port=8080):
    """启动服务器"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, SearchAPIHandler)
    
    print(f"🚀 服务器启动成功!")
    print(f"📱 访问地址: http://localhost:{port}")
    print(f"🔍 API接口: http://localhost:{port}/api/search")
    print(f"🔗 BV解析: http://localhost:{port}/api/parse")
    print(f"⏹️  按 Ctrl+C 停止服务器")
    
    # 自动打开浏览器
    try:
        webbrowser.open(f'http://localhost:{port}')
    except:
        pass
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")
        httpd.shutdown()

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='B站视频搜索服务后端')
    parser.add_argument('--port', type=int, default=8080, help='服务器端口 (默认: 8080)')
    args = parser.parse_args()
    
    start_server(args.port)
