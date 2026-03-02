#!/usr/bin/env python3
"""
测试系统连接
"""

import requests
import time
import sys

def test_connection():
    """测试系统连接"""
    print("测试AI长期存储系统连接...")
    
    # 等待系统启动
    print("等待系统启动...")
    time.sleep(3)
    
    # 测试健康检查
    try:
        response = requests.get('http://127.0.0.1:8080/api/health', timeout=5)
        if response.status_code == 200:
            print("✅ 健康检查成功!")
            print(f"响应: {response.json()}")
            return True
        else:
            print(f"❌ 健康检查失败: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到服务器")
        print("请确保系统正在运行: python simple_start.py")
        return False
    except Exception as e:
        print(f"❌ 连接错误: {e}")
        return False

def test_chat():
    """测试聊天功能"""
    print("\n测试聊天功能...")
    try:
        data = {
            "message": "你好，这是一个测试消息",
            "images": []
        }
        response = requests.post('http://127.0.0.1:8080/api/chat', 
                               json=data, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ 聊天功能正常!")
                print(f"AI回复: {result.get('ai_reply', '')[:100]}...")
                return True
            else:
                print(f"❌ 聊天功能失败: {result.get('error')}")
                return False
        else:
            print(f"❌ 聊天请求失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 聊天测试错误: {e}")
        return False

def main():
    """主函数"""
    print("=" * 50)
    print("AI长期存储系统连接测试")
    print("=" * 50)
    
    # 测试连接
    if not test_connection():
        print("\n❌ 系统连接失败，请检查:")
        print("1. 系统是否正在运行: python simple_start.py")
        print("2. 端口8080是否被占用")
        print("3. 防火墙是否阻止了连接")
        sys.exit(1)
    
    # 测试聊天
    if test_chat():
        print("\n🎉 系统测试成功!")
        print("现在可以在浏览器中访问: http://127.0.0.1:8080")
    else:
        print("\n⚠️ 聊天功能测试失败，但系统基本可用")

if __name__ == "__main__":
    main()





























