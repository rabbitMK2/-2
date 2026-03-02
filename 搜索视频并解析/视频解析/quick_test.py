"""
快速测试B站解析
"""
import requests

def test_bilibili_api():
    """直接测试B站API"""
    # 测试短链接ID
    short_id = "586pA2n"
    api_url = f"https://api.bilibili.com/x/web-interface/view?bvid={short_id}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Referer': 'https://www.bilibili.com/',
    }
    
    print(f"测试API: {api_url}")
    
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
    test_bilibili_api()
