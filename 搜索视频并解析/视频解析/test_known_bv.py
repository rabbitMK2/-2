"""
测试已知BV号
"""
import requests

def test_known_bv():
    """测试已知的BV号"""
    # 使用一个已知的BV号进行测试
    bv_id = "BV1xx411c7mu"  # 这是一个公开的测试视频
    api_url = f"https://api.bilibili.com/x/web-interface/view?bvid={bv_id}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'https://www.bilibili.com/',
    }
    
    print(f"测试BV号: {bv_id}")
    print(f"API URL: {api_url}")
    
    try:
        response = requests.get(api_url, headers=headers, timeout=10)
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"响应: {data}")
            
            if data.get('code') == 0:
                video_data = data['data']
                print(f"✅ 成功获取视频信息:")
                print(f"  标题: {video_data.get('title', 'N/A')}")
                print(f"  UP主: {video_data.get('owner', {}).get('name', 'N/A')}")
                print(f"  播放量: {video_data.get('stat', {}).get('view', 0):,}")
            else:
                print(f"❌ API错误: {data.get('message', '未知错误')}")
        else:
            print(f"❌ HTTP错误: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 请求失败: {e}")

if __name__ == "__main__":
    test_known_bv()
