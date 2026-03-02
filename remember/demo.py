#!/usr/bin/env python3
"""
AI长期存储系统演示脚本
"""

import time
import requests
import json

def demo_chat():
    """演示聊天功能"""
    print("🤖 演示聊天功能")
    print("-" * 30)
    
    # 模拟用户对话
    conversations = [
        "你好，请帮我记住今天学习了Python编程",
        "我还学习了Flask框架，这很重要",
        "请记住我的生日是12月25日",
        "搜索一下关于Python的记忆"
    ]
    
    base_url = "http://localhost:5000"
    
    for i, message in enumerate(conversations, 1):
        print(f"\n对话 {i}: {message}")
        
        try:
            if "搜索" in message:
                # 搜索功能
                response = requests.post(f"{base_url}/api/search", 
                                       json={"query": "Python,编程"}, timeout=10)
                if response.status_code == 200:
                    result = response.json()
                    if result.get('success'):
                        print(f"🔍 找到 {result.get('count', 0)} 条相关记忆")
                        for j, memory in enumerate(result.get('results', [])[:3], 1):
                            print(f"  {j}. {memory.get('content', '')[:50]}...")
                    else:
                        print(f"❌ 搜索失败: {result.get('error')}")
            else:
                # 聊天功能
                response = requests.post(f"{base_url}/api/chat", 
                                       json={"message": message, "images": []}, timeout=30)
                if response.status_code == 200:
                    result = response.json()
                    if result.get('success'):
                        print(f"✅ AI回复: {result.get('ai_reply', '')[:100]}...")
                        print(f"📝 关键词: {', '.join(result.get('keywords', []))}")
                    else:
                        print(f"❌ 聊天失败: {result.get('error')}")
                else:
                    print(f"❌ 请求失败: {response.status_code}")
        except Exception as e:
            print(f"❌ 异常: {e}")
        
        time.sleep(2)  # 避免请求过快

def demo_stats():
    """演示统计功能"""
    print("\n📊 演示统计功能")
    print("-" * 30)
    
    base_url = "http://localhost:5000"
    
    try:
        response = requests.get(f"{base_url}/api/stats", timeout=5)
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                stats = result.get('stats', {})
                print(f"📈 长期记忆: {stats.get('long_term_count', 0)} 条")
                print(f"📈 临时记忆: {stats.get('temp_count', 0)} 条")
                print(f"📈 总关键词: {stats.get('total_keywords', 0)} 个")
            else:
                print(f"❌ 统计失败: {result.get('error')}")
        else:
            print(f"❌ 统计请求失败: {response.status_code}")
    except Exception as e:
        print(f"❌ 统计异常: {e}")

def demo_new_session():
    """演示新会话功能"""
    print("\n🆕 演示新会话功能")
    print("-" * 30)
    
    base_url = "http://localhost:5000"
    
    try:
        response = requests.post(f"{base_url}/api/new_session", timeout=10)
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print(f"✅ 会话总结: {result.get('summary', '')[:100]}...")
                print(f"🏷️ 关键词: {', '.join(result.get('keywords', []))}")
            else:
                print(f"❌ 新会话失败: {result.get('error')}")
        else:
            print(f"❌ 新会话请求失败: {response.status_code}")
    except Exception as e:
        print(f"❌ 新会话异常: {e}")

def check_system():
    """检查系统状态"""
    print("🔍 检查系统状态")
    print("-" * 30)
    
    base_url = "http://localhost:5000"
    
    try:
        response = requests.get(f"{base_url}/api/health", timeout=5)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ 系统状态: {result.get('status', 'unknown')}")
            print(f"⏰ 时间戳: {result.get('timestamp', 'unknown')}")
            return True
        else:
            print(f"❌ 系统状态检查失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 系统检查异常: {e}")
        return False

def main():
    """主函数"""
    print("=" * 50)
    print("🎯 AI长期存储系统演示")
    print("=" * 50)
    print("请确保系统已启动 (python start.py 或 start.bat)")
    print()
    
    # 检查系统状态
    if not check_system():
        print("\n❌ 系统未启动或无法访问")
        print("请先运行: python start.py")
        return
    
    print("\n✅ 系统运行正常，开始演示...")
    
    # 演示各项功能
    demo_chat()
    demo_stats()
    demo_new_session()
    
    print("\n" + "=" * 50)
    print("🎉 演示完成！")
    print("=" * 50)
    print("💡 提示:")
    print("- 打开浏览器访问 http://localhost:5000 使用Web界面")
    print("- 运行 python test_system.py 进行完整测试")
    print("- 查看 README.md 了解详细使用说明")

if __name__ == "__main__":
    main()





























