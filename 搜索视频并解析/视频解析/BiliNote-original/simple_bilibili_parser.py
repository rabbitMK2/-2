"""
简化的B站解析器
直接处理短链接ID
"""
import requests
import re
from typing import Dict, Any, Optional

class SimpleBilibiliParser:
    """简化的B站解析器"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://www.bilibili.com/',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
    
    def extract_video_id(self, url: str) -> Optional[str]:
        """提取视频ID"""
        print(f"处理URL: {url}")
        
        # 处理短链接 - 需要先解析成完整URL
        if 'b23.tv' in url:
            print("检测到短链接，正在解析...")
            resolved_url = self.resolve_short_url(url)
            if resolved_url:
                print(f"短链接解析成功: {resolved_url}")
                url = resolved_url
            else:
                print("短链接解析失败")
                return None
        
        # 处理完整URL
        patterns = [
            r'BV[a-zA-Z0-9]+',
            r'av(\d+)',
            r'video/([a-zA-Z0-9]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                if 'BV' in pattern:
                    return match.group(0)
                elif 'av' in pattern:
                    return f"av{match.group(1)}"
                else:
                    video_id = match.group(1) if match.groups() else match.group(0)
                    if video_id.startswith('BV'):
                        return video_id
                    elif video_id.isdigit():
                        return f"av{video_id}"
                    else:
                        return video_id
        
        return None
    
    def resolve_short_url(self, short_url: str) -> Optional[str]:
        """解析B站短链接"""
        try:
            print(f"正在解析短链接: {short_url}")
            
            # 尝试多种方法解析短链接
            methods = [
                lambda: requests.get(short_url, headers=self.headers, allow_redirects=True, timeout=10),
                lambda: requests.get(short_url, headers={**self.headers, 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}, allow_redirects=True, timeout=10),
                lambda: requests.get(short_url, allow_redirects=True, timeout=10)
            ]
            
            for i, method in enumerate(methods):
                try:
                    print(f"尝试方法 {i+1}...")
                    response = method()
                    if response.status_code == 200:
                        resolved_url = response.url
                        print(f"解析成功: {resolved_url}")
                        return resolved_url
                except Exception as e:
                    print(f"方法 {i+1} 失败: {e}")
                    continue
            
            print("所有解析方法都失败了")
            return None
            
        except Exception as e:
            print(f"解析短链接失败: {e}")
            return None
    
    def get_video_info(self, url: str) -> Dict[str, Any]:
        """获取视频信息"""
        try:
            video_id = self.extract_video_id(url)
            print(f"提取的视频ID: {video_id}")
            
            if not video_id:
                return {"error": "无法提取视频ID"}
            
            # 构建API URL
            if video_id.startswith('BV'):
                api_url = f"https://api.bilibili.com/x/web-interface/view?bvid={video_id}"
            elif video_id.startswith('av'):
                aid = video_id[2:]
                api_url = f"https://api.bilibili.com/x/web-interface/view?aid={aid}"
            else:
                # 尝试作为BV号处理
                api_url = f"https://api.bilibili.com/x/web-interface/view?bvid={video_id}"
            
            print(f"API URL: {api_url}")
            
            response = requests.get(api_url, headers=self.headers, timeout=10)
            print(f"API响应状态: {response.status_code}")
            
            if response.status_code != 200:
                return {"error": f"API请求失败: {response.status_code}"}
            
            data = response.json()
            print(f"API响应数据: {data}")
            
            if data.get('code') != 0:
                return {"error": f"API返回错误: {data.get('message', '未知错误')}"}
            
            video_data = data['data']
            
            # 提取基本信息
            video_info = {
                'title': video_data.get('title', ''),
                'description': video_data.get('desc', ''),
                'duration': video_data.get('duration', 0),
                'view_count': video_data.get('stat', {}).get('view', 0),
                'like_count': video_data.get('stat', {}).get('like', 0),
                'coin_count': video_data.get('stat', {}).get('coin', 0),
                'favorite_count': video_data.get('stat', {}).get('favorite', 0),
                'reply_count': video_data.get('stat', {}).get('reply', 0),
                'share_count': video_data.get('stat', {}).get('share', 0),
                'danmaku_count': video_data.get('stat', {}).get('danmaku', 0),
                'owner': video_data.get('owner', {}).get('name', ''),
                'pub_date': video_data.get('pubdate', 0),
                'tname': video_data.get('tname', ''),
                'tags': [tag.get('tag_name', '') for tag in video_data.get('tags', [])],
                'pages': video_data.get('pages', []),
                'video_id': video_id,
                'url': url
            }
            
            return video_info
            
        except Exception as e:
            return {"error": f"获取视频信息时出错: {str(e)}"}

# 创建全局实例
simple_bilibili_parser = SimpleBilibiliParser()
