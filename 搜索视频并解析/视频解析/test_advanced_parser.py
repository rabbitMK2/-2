"""
测试高级B站解析器
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'BiliNote-original'))

from advanced_bilibili_parser import advanced_bilibili_parser

def test_advanced_parser():
    """测试高级解析器"""
    test_url = "https://b23.tv/586pA2n"
    print(f"测试URL: {test_url}")
    print("=" * 60)
    
    # 测试短链接解析
    print("1. 测试短链接解析...")
    resolved_url = advanced_bilibili_parser.resolve_short_url(test_url)
    if resolved_url:
        print(f"✅ 短链接解析成功: {resolved_url}")
    else:
        print("❌ 短链接解析失败")
        return
    
    # 测试视频ID提取
    print("\n2. 测试视频ID提取...")
    video_id = advanced_bilibili_parser.extract_video_id(test_url)
    if video_id:
        print(f"✅ 视频ID提取成功: {video_id}")
    else:
        print("❌ 视频ID提取失败")
        return
    
    # 测试获取视频信息
    print("\n3. 测试获取视频信息...")
    video_info = advanced_bilibili_parser.get_video_info(test_url)
    
    if "error" in video_info:
        print(f"❌ 获取视频信息失败: {video_info['error']}")
    else:
        print("✅ 成功获取视频信息:")
        print(f"  标题: {video_info.get('title', 'N/A')}")
        print(f"  UP主: {video_info.get('owner', 'N/A')}")
        print(f"  播放量: {video_info.get('view_count', 0):,}")
        print(f"  点赞数: {video_info.get('like_count', 0):,}")
        print(f"  分区: {video_info.get('tname', 'N/A')}")
        print(f"  标签: {', '.join(video_info.get('tags', [])[:5])}")

if __name__ == "__main__":
    test_advanced_parser()
