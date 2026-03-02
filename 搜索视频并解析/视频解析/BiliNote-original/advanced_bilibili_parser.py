"""
高级B站解析器
支持多种短链接解析方法
"""
import requests
import re
from typing import Dict, Any, Optional
import json

class AdvancedBilibiliParser:
    """高级B站解析器"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Referer': 'https://www.bilibili.com/',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Cache-Control': 'max-age=0',
        }
    
    def resolve_short_url(self, short_url: str) -> Optional[str]:
        """解析B站短链接"""
        print(f"正在解析短链接: {short_url}")
        
        # 方法1: 直接请求短链接
        try:
            response = requests.get(short_url, headers=self.headers, allow_redirects=True, timeout=15)
            if response.status_code == 200:
                resolved_url = response.url
                print(f"方法1成功: {resolved_url}")
                return resolved_url
        except Exception as e:
            print(f"方法1失败: {e}")
        
        # 方法2: 使用不同的User-Agent
        try:
            headers2 = {**self.headers, 'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1'}
            response = requests.get(short_url, headers=headers2, allow_redirects=True, timeout=15)
            if response.status_code == 200:
                resolved_url = response.url
                print(f"方法2成功: {resolved_url}")
                return resolved_url
        except Exception as e:
            print(f"方法2失败: {e}")
        
        # 方法3: 使用B站API解析短链接
        try:
            short_id = short_url.split('/')[-1]
            api_url = f"https://api.bilibili.com/x/share/click?build=0&buvid=&oid=&platform=pc&share_channel=COPY&share_id=public&share_mode=1&sid=&text={short_id}"
            
            response = requests.get(api_url, headers=self.headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get('code') == 0 and 'content' in data:
                    content = data['content']
                    if 'link' in content:
                        resolved_url = content['link']
                        print(f"方法3成功: {resolved_url}")
                        return resolved_url
        except Exception as e:
            print(f"方法3失败: {e}")
        
        # 方法4: 尝试从页面内容中提取
        try:
            response = requests.get(short_url, headers=self.headers, timeout=15)
            if response.status_code == 200:
                # 从页面内容中查找BV号
                content = response.text
                bv_match = re.search(r'BV[a-zA-Z0-9]+', content)
                if bv_match:
                    bv_id = bv_match.group()
                    resolved_url = f"https://www.bilibili.com/video/{bv_id}"
                    print(f"方法4成功: {resolved_url}")
                    return resolved_url
        except Exception as e:
            print(f"方法4失败: {e}")
        
        print("所有解析方法都失败了")
        return None
    
    def extract_video_id(self, url: str) -> Optional[str]:
        """提取视频ID"""
        print(f"处理URL: {url}")
        
        # 处理短链接
        if 'b23.tv' in url or 'bili' in url:
            resolved_url = self.resolve_short_url(url)
            if resolved_url:
                url = resolved_url
            else:
                return None
        
        # 提取BV号或av号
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
                return {"error": "无效的视频ID格式"}
            
            print(f"API URL: {api_url}")
            
            response = requests.get(api_url, headers=self.headers, timeout=10)
            print(f"API响应状态: {response.status_code}")
            
            if response.status_code != 200:
                return {"error": f"API请求失败: {response.status_code}"}
            
            data = response.json()
            print(f"API响应: {data}")
            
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
advanced_bilibili_parser = AdvancedBilibiliParser()
