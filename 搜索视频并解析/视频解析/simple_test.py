"""
简单测试B站URL解析
"""
import requests
import re

def test_short_url():
    """测试短链接解析"""
    url = "https://b23.tv/586pA2n"
    print(f"测试短链接: {url}")
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://www.bilibili.com/',
        }
        
        response = requests.get(url, headers=headers, allow_redirects=True, timeout=10)
        print(f"状态码: {response.status_code}")
        print(f"最终URL: {response.url}")
        
        # 尝试提取BV号
        bv_match = re.search(r'BV[a-zA-Z0-9]+', response.url)
        if bv_match:
            print(f"找到BV号: {bv_match.group()}")
        else:
            print("未找到BV号")
            
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    test_short_url()
