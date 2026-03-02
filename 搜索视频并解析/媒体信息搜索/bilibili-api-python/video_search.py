#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
B站视频搜索功能
基于 bilibili-api-python 库
"""

import asyncio
import json
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'bilibili-parse'))
from bilibili_api import search, video
from bilibili_parse import BilibiliParser

class BilibiliVideoSearcher:
    def __init__(self):
        self.search_results = []
        self.parser = BilibiliParser()  # 初始化解析器
    
    async def search_videos(self, keyword, page=1, page_size=20):
        """
        搜索视频
        
        Args:
            keyword (str): 搜索关键词
            page (int): 页码
            page_size (int): 每页数量
            
        Returns:
            list: 搜索结果列表
        """
        try:
            # 使用搜索API
            search_result = await search.search_by_type(
                keyword=keyword,
                search_type=search.SearchObjectType.VIDEO,
                page=page
            )
            
            videos = []
            for item in search_result.get('result', []):
                bvid = item.get('bvid', '')
                video_info = {
                    'bvid': bvid,
                    'title': item.get('title', ''),
                    'author': item.get('author', ''),
                    'description': item.get('description', ''),
                    'duration': item.get('duration', ''),
                    'play_count': item.get('play', 0),
                    'like_count': item.get('like', 0),
                    'coin_count': item.get('coin', 0),
                    'favorite_count': item.get('favorite', 0),
                    'share_count': item.get('share', 0),
                    'reply_count': item.get('reply', 0),
                    'pic': item.get('pic', ''),
                    'pubdate': item.get('pubdate', 0),
                    'tag': item.get('tag', ''),
                    'tname': item.get('tname', ''),
                    'url': self.parser.bv_to_url(bvid)  # 添加完整URL
                }
                videos.append(video_info)
            
            self.search_results = videos
            return videos
            
        except Exception as e:
            print(f"搜索出错: {e}")
            return []
    
    async def get_video_detail(self, bvid):
        """
        获取视频详细信息
        
        Args:
            bvid (str): 视频BV号
            
        Returns:
            dict: 视频详细信息
        """
        try:
            v = video.Video(bvid=bvid)
            info = await v.get_info()
            return info
        except Exception as e:
            print(f"获取视频详情出错: {e}")
            return {}
    
    async def get_video_stat(self, bvid):
        """
        获取视频统计数据
        
        Args:
            bvid (str): 视频BV号
            
        Returns:
            dict: 视频统计数据
        """
        try:
            v = video.Video(bvid=bvid)
            stat = await v.get_stat()
            return stat
        except Exception as e:
            print(f"获取视频统计出错: {e}")
            return {}
    
    def save_results_to_file(self, filename='search_results.json'):
        """
        保存搜索结果到文件
        
        Args:
            filename (str): 文件名
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.search_results, f, ensure_ascii=False, indent=2)
            print(f"搜索结果已保存到 {filename}")
        except Exception as e:
            print(f"保存文件出错: {e}")

async def main():
    """主函数 - 示例用法"""
    searcher = BilibiliVideoSearcher()
    
    # 搜索视频
    keyword = input("请输入搜索关键词: ")
    results = await searcher.search_videos(keyword)
    
    if results:
        print(f"\n找到 {len(results)} 个视频:")
        for i, video in enumerate(results[:5], 1):  # 只显示前5个
            print(f"{i}. {video['title']}")
            print(f"   作者: {video['author']}")
            print(f"   播放量: {video['play_count']}")
            print(f"   时长: {video['duration']}")
            print(f"   BV号: {video['bvid']}")
            print(f"   链接: {video['url']}")
            print("-" * 50)
        
        # 保存结果
        searcher.save_results_to_file()
    else:
        print("没有找到相关视频")

if __name__ == "__main__":
    asyncio.run(main())
