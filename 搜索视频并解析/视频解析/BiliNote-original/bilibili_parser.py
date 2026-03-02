"""
B站视频解析模块
实现真正的B站视频内容提取和分析
"""
import re
import requests
import json
from typing import Dict, Any, Optional
import urllib.parse

class BilibiliParser:
    """B站视频解析器"""
    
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
        """从B站URL中提取视频ID"""
        print(f"开始提取视频ID，原始URL: {url}")
        
        # 处理短链接
        if 'b23.tv' in url or 'bili' in url:
            print("检测到短链接，正在解析...")
            resolved_url = self.resolve_short_url(url)
            if resolved_url:
                url = resolved_url
                print(f"短链接解析成功: {url}")
            else:
                print("短链接解析失败")
                return None
        
        # 定义匹配模式
        patterns = [
            (r'BV[a-zA-Z0-9]+', 'BV'),
            (r'av(\d+)', 'av'),
            (r'video/([a-zA-Z0-9]+)', 'video'),
            (r'bilibili\.com/video/([a-zA-Z0-9]+)', 'bilibili_video'),
            (r'bilibili\.com/video/av(\d+)', 'bilibili_av'),
        ]
        
        for pattern, pattern_type in patterns:
            match = re.search(pattern, url)
            if match:
                print(f"匹配到模式 {pattern_type}: {match.group()}")
                if pattern_type == 'BV':
                    return match.group(0)
                elif pattern_type in ['av', 'bilibili_av']:
                    return f"av{match.group(1)}"
                else:
                    # 对于其他格式，尝试判断是BV还是av
                    video_id = match.group(1) if match.groups() else match.group(0)
                    print(f"提取的视频ID: {video_id}")
                    if video_id.startswith('BV'):
                        return video_id
                    elif video_id.isdigit():
                        return f"av{video_id}"
                    else:
                        return video_id
        
        print("未能匹配任何模式")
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
        """获取视频详细信息"""
        try:
            print(f"原始URL: {url}")
            video_id = self.extract_video_id(url)
            print(f"提取的视频ID: {video_id}")
            if not video_id:
                # 尝试备用方法：直接使用短链接ID
                if 'b23.tv' in url:
                    short_id = url.split('/')[-1]
                    print(f"尝试使用短链接ID: {short_id}")
                    # 直接尝试使用短链接ID调用API
                    try:
                        api_url = f"https://api.bilibili.com/x/web-interface/view?bvid={short_id}"
                        response = requests.get(api_url, headers=self.headers, timeout=10)
                        if response.status_code == 200:
                            data = response.json()
                            if data.get('code') == 0:
                                print("使用短链接ID成功获取视频信息")
                                video_id = short_id
                            else:
                                return {"error": f"API返回错误: {data.get('message', '未知错误')}"}
                        else:
                            return {"error": f"API请求失败: {response.status_code}"}
                    except Exception as e:
                        return {"error": f"备用方法失败: {str(e)}"}
                else:
                    return {"error": "无法从URL中提取视频ID"}
            
            # 获取视频基本信息
            info_url = f"https://api.bilibili.com/x/web-interface/view?bvid={video_id}" if video_id.startswith('BV') else f"https://api.bilibili.com/x/web-interface/view?aid={video_id[2:]}"
            
            response = requests.get(info_url, headers=self.headers, timeout=10)
            if response.status_code != 200:
                return {"error": f"API请求失败: {response.status_code}"}
            
            data = response.json()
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
                'tname': video_data.get('tname', ''),  # 分区名称
                'tags': [tag.get('tag_name', '') for tag in video_data.get('tags', [])],
                'pages': video_data.get('pages', []),
                'video_id': video_id,
                'url': url
            }
            
            return video_info
            
        except Exception as e:
            return {"error": f"解析视频信息时出错: {str(e)}"}
    
    def get_video_subtitle(self, video_id: str) -> str:
        """获取视频字幕内容"""
        try:
            # 获取字幕信息
            subtitle_url = f"https://api.bilibili.com/x/player/v2?bvid={video_id}&cid="
            
            # 这里需要先获取cid，简化处理
            # 实际应用中需要更复杂的逻辑来获取字幕
            return "字幕内容需要进一步实现"
            
        except Exception as e:
            return f"获取字幕失败: {str(e)}"
    
    def get_video_comments(self, video_id: str, limit: int = 20) -> list:
        """获取视频评论（简化版）"""
        try:
            # 这里可以实现获取评论的逻辑
            # 由于B站API限制，这里返回空列表
            return []
        except Exception as e:
            return []
    
    def analyze_video_content(self, video_info: Dict[str, Any]) -> Dict[str, Any]:
        """分析视频内容"""
        analysis = {
            'content_type': 'unknown',
            'main_topics': [],
            'difficulty_level': 'unknown',
            'target_audience': 'unknown',
            'key_points': [],
            'summary': ''
        }
        
        # 基于标题和描述分析内容类型
        title = video_info.get('title', '').lower()
        description = video_info.get('description', '').lower()
        tags = [tag.lower() for tag in video_info.get('tags', [])]
        
        # 内容类型判断
        if any(keyword in title for keyword in ['教程', '教学', '学习', '课程', '知识']):
            analysis['content_type'] = 'educational'
        elif any(keyword in title for keyword in ['游戏', '游戏攻略', '游戏解说']):
            analysis['content_type'] = 'gaming'
        elif any(keyword in title for keyword in ['科技', '技术', '编程', '代码']):
            analysis['content_type'] = 'technology'
        elif any(keyword in title for keyword in ['生活', '日常', 'vlog']):
            analysis['content_type'] = 'lifestyle'
        elif any(keyword in title for keyword in ['音乐', '歌曲', '翻唱']):
            analysis['content_type'] = 'music'
        else:
            analysis['content_type'] = 'entertainment'
        
        # 难度等级判断
        if any(keyword in title for keyword in ['入门', '基础', '新手', '简单']):
            analysis['difficulty_level'] = 'beginner'
        elif any(keyword in title for keyword in ['进阶', '高级', '专业', '深入']):
            analysis['difficulty_level'] = 'advanced'
        else:
            analysis['difficulty_level'] = 'intermediate'
        
        # 目标受众判断
        if any(keyword in title for keyword in ['学生', '大学生', '考研', '考试']):
            analysis['target_audience'] = 'students'
        elif any(keyword in title for keyword in ['职场', '工作', '面试', '职场技能']):
            analysis['target_audience'] = 'professionals'
        elif any(keyword in title for keyword in ['儿童', '小朋友', '亲子']):
            analysis['target_audience'] = 'children'
        else:
            analysis['target_audience'] = 'general'
        
        # 提取关键点
        key_points = []
        if video_info.get('tags'):
            key_points.extend(video_info['tags'][:5])  # 取前5个标签作为关键点
        
        # 从标题中提取关键词
        title_keywords = re.findall(r'[\u4e00-\u9fff]+', video_info.get('title', ''))
        key_points.extend(title_keywords[:3])
        
        analysis['key_points'] = list(set(key_points))[:8]  # 去重并限制数量
        
        # 生成摘要
        duration = video_info.get('duration', 0)
        duration_min = duration // 60
        duration_sec = duration % 60
        
        analysis['summary'] = f"""
视频标题: {video_info.get('title', '')}
视频时长: {duration_min}分{duration_sec}秒
UP主: {video_info.get('owner', '')}
分区: {video_info.get('tname', '')}
播放量: {video_info.get('view_count', 0):,}
点赞数: {video_info.get('like_count', 0):,}
内容类型: {analysis['content_type']}
难度等级: {analysis['difficulty_level']}
目标受众: {analysis['target_audience']}
关键标签: {', '.join(analysis['key_points'])}
        """.strip()
        
        return analysis

# 创建全局实例
bilibili_parser = BilibiliParser()
