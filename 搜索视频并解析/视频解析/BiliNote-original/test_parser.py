"""
测试B站解析器
"""
from bilibili_parser import bilibili_parser

def test_parser():
    """测试解析器"""
    test_url = "https://b23.tv/586pA2n"
    print(f"测试URL: {test_url}")
    
    # 测试视频ID提取
    video_id = bilibili_parser.extract_video_id(test_url)
    print(f"提取的视频ID: {video_id}")
    
    if video_id:
        # 测试获取视频信息
        video_info = bilibili_parser.get_video_info(test_url)
        if "error" in video_info:
            print(f"错误: {video_info['error']}")
        else:
            print(f"成功获取视频信息:")
            print(f"  标题: {video_info.get('title', 'N/A')}")
            print(f"  UP主: {video_info.get('owner', 'N/A')}")
            print(f"  播放量: {video_info.get('view_count', 0):,}")

if __name__ == "__main__":
    test_parser()
