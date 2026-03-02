"""
测试B站链接解析功能
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'BiliNote-original'))

from bilibili_parser import bilibili_parser

def test_url_parsing():
    """测试URL解析功能"""
    test_urls = [
        "https://b23.tv/586pA2n",
        "https://www.bilibili.com/video/BV1xx411c7mu",
        "https://www.bilibili.com/video/av123456789",
        "https://bilibili.com/video/BV1xx411c7mu",
    ]
    
    for url in test_urls:
        print(f"\n测试URL: {url}")
        print("-" * 50)
        
        # 测试视频ID提取
        video_id = bilibili_parser.extract_video_id(url)
        print(f"提取的视频ID: {video_id}")
        
        if video_id:
            # 测试获取视频信息
            video_info = bilibili_parser.get_video_info(url)
            if "error" in video_info:
                print(f"获取视频信息失败: {video_info['error']}")
            else:
                print(f"视频标题: {video_info.get('title', 'N/A')}")
                print(f"UP主: {video_info.get('owner', 'N/A')}")
                print(f"播放量: {video_info.get('view_count', 0):,}")
        else:
            print("无法提取视频ID")

if __name__ == "__main__":
    test_url_parsing()
