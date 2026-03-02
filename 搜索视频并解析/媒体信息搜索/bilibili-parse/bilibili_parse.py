#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
B站视频解析工具
用于将BV号转换为完整的URL链接
"""

import re
import requests
from urllib.parse import urlparse, parse_qs

class BilibiliParser:
    def __init__(self):
        self.base_url = "https://www.bilibili.com"
        self.api_base = "https://api.bilibili.com"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://www.bilibili.com/',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
    
    def bv_to_url(self, bvid):
        """
        将BV号转换为完整的B站视频URL
        
        Args:
            bvid (str): B站视频BV号，如 "BV1xx411c7mD"
            
        Returns:
            str: 完整的视频URL
        """
        if not bvid:
            return ""
        
        # 确保BV号格式正确
        if not bvid.startswith('BV'):
            if bvid.startswith('bv'):
                bvid = 'BV' + bvid[2:]
            else:
                bvid = 'BV' + bvid
        
        # 构建完整URL
        video_url = f"{self.base_url}/video/{bvid}"
        return video_url
    
    def get_video_info(self, bvid):
        """
        获取视频详细信息
        
        Args:
            bvid (str): B站视频BV号
            
        Returns:
            dict: 视频信息字典
        """
        try:
            # 构建API URL
            api_url = f"{self.api_base}/x/web-interface/view"
            params = {'bvid': bvid}
            
            response = self.session.get(api_url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('code') == 0:
                video_data = data.get('data', {})
                return {
                    'bvid': bvid,
                    'title': video_data.get('title', ''),
                    'author': video_data.get('owner', {}).get('name', ''),
                    'description': video_data.get('desc', ''),
                    'duration': self._format_duration(video_data.get('duration', 0)),
                    'play_count': video_data.get('stat', {}).get('view', 0),
                    'like_count': video_data.get('stat', {}).get('like', 0),
                    'coin_count': video_data.get('stat', {}).get('coin', 0),
                    'favorite_count': video_data.get('stat', {}).get('favorite', 0),
                    'share_count': video_data.get('stat', {}).get('share', 0),
                    'reply_count': video_data.get('stat', {}).get('reply', 0),
                    'pic': video_data.get('pic', ''),
                    'pubdate': video_data.get('pubdate', 0),
                    'tname': video_data.get('tname', ''),
                    'url': self.bv_to_url(bvid)
                }
            else:
                print(f"获取视频信息失败: {data.get('message', '未知错误')}")
                return {}
                
        except Exception as e:
            print(f"获取视频信息出错: {e}")
            return {}
    
    def _format_duration(self, seconds):
        """
        格式化时长
        
        Args:
            seconds (int): 秒数
            
        Returns:
            str: 格式化的时长字符串
        """
        if not seconds:
            return "00:00"
        
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        seconds = seconds % 60
        
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        else:
            return f"{minutes:02d}:{seconds:02d}"
    
    def batch_bv_to_url(self, bvid_list):
        """
        批量转换BV号为URL
        
        Args:
            bvid_list (list): BV号列表
            
        Returns:
            list: URL列表
        """
        urls = []
        for bvid in bvid_list:
            url = self.bv_to_url(bvid)
            urls.append(url)
        return urls
    
    def extract_bv_from_url(self, url):
        """
        从URL中提取BV号
        
        Args:
            url (str): B站视频URL
            
        Returns:
            str: BV号
        """
        # 匹配BV号的正则表达式
        bv_pattern = r'BV[a-zA-Z0-9]+'
        match = re.search(bv_pattern, url)
        
        if match:
            return match.group()
        return ""
    
    def is_valid_bv(self, bvid):
        """
        验证BV号格式是否正确
        
        Args:
            bvid (str): BV号
            
        Returns:
            bool: 是否为有效的BV号
        """
        if not bvid:
            return False
        
        # BV号格式：BV + 10位字符
        bv_pattern = r'^BV[a-zA-Z0-9]{10}$'
        return bool(re.match(bv_pattern, bvid))

def main():
    """主函数 - 示例用法"""
    parser = BilibiliParser()
    
    # 示例BV号
    test_bvids = [
        "BV1xx411c7mD",
        "BV1uv411q7Mv",
        "BV1GJ411x7h7"
    ]
    
    print("=== B站视频解析工具 ===")
    print()
    
    for bvid in test_bvids:
        print(f"BV号: {bvid}")
        
        # 转换为URL
        url = parser.bv_to_url(bvid)
        print(f"URL: {url}")
        
        # 获取视频信息
        info = parser.get_video_info(bvid)
        if info:
            print(f"标题: {info.get('title', 'N/A')}")
            print(f"作者: {info.get('author', 'N/A')}")
            print(f"时长: {info.get('duration', 'N/A')}")
            print(f"播放量: {info.get('play_count', 0)}")
        else:
            print("获取视频信息失败")
        
        print("-" * 50)

if __name__ == "__main__":
    main()
