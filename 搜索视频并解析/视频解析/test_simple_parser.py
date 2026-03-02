"""
测试简化版B站解析器
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'BiliNote-original'))

from simple_bilibili_parser import simple_bilibili_parser

def test_simple_parser():
    """测试简化解析器"""
    test_url = "https://b23.tv/586pA2n"
    print(f"测试URL: {test_url}")
    print("=" * 50)
    
    # 测试视频ID提取
    video_id = simple_bilibili_parser.extract_video_id(test_url)
    print(f"提取的视频ID: {video_id}")
    
    if video_id:
        # 测试获取视频信息
        print("\n正在获取视频信息...")
        video_info = simple_bilibili_parser.get_video_info(test_url)
        
        if "error" in video_info:
            print(f"❌ 错误: {video_info['error']}")
        else:
            print("✅ 成功获取视频信息:")
            print(f"  标题: {video_info.get('title', 'N/A')}")
            print(f"  UP主: {video_info.get('owner', 'N/A')}")
            print(f"  播放量: {video_info.get('view_count', 0):,}")
            print(f"  点赞数: {video_info.get('like_count', 0):,}")
            print(f"  分区: {video_info.get('tname', 'N/A')}")
            print(f"  标签: {', '.join(video_info.get('tags', [])[:5])}")
    else:
        print("❌ 无法提取视频ID")

if __name__ == "__main__":
    test_simple_parser()
