#!/usr/bin/env python3
"""
AI长期存储系统测试脚本
"""

import requests
import json
import time
import os
from pathlib import Path

class SystemTester:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
        self.test_results = []
    
    def test_health(self):
        """测试健康检查"""
        print("测试健康检查...")
        try:
            response = requests.get(f"{self.base_url}/api/health", timeout=5)
            if response.status_code == 200:
                print("✓ 健康检查通过")
                return True
            else:
                print(f"✗ 健康检查失败: {response.status_code}")
                return False
        except Exception as e:
            print(f"✗ 健康检查异常: {e}")
            return False
    
    def test_chat(self):
        """测试聊天功能"""
        print("测试聊天功能...")
        try:
            data = {
                "message": "你好，请帮我记住今天学习了Python编程",
                "images": []
            }
            response = requests.post(f"{self.base_url}/api/chat", 
                                   json=data, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    print("✓ 聊天功能正常")
                    print(f"  AI回复: {result.get('ai_reply', '')[:100]}...")
                    print(f"  关键词: {result.get('keywords', [])}")
                    return True
                else:
                    print(f"✗ 聊天功能失败: {result.get('error')}")
                    return False
            else:
                print(f"✗ 聊天请求失败: {response.status_code}")
                return False
        except Exception as e:
            print(f"✗ 聊天测试异常: {e}")
            return False
    
    def test_search(self):
        """测试搜索功能"""
        print("测试搜索功能...")
        try:
            data = {"query": "Python,编程"}
            response = requests.post(f"{self.base_url}/api/search", 
                                   json=data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    print(f"✓ 搜索功能正常，找到 {result.get('count', 0)} 条结果")
                    return True
                else:
                    print(f"✗ 搜索功能失败: {result.get('error')}")
                    return False
            else:
                print(f"✗ 搜索请求失败: {response.status_code}")
                return False
        except Exception as e:
            print(f"✗ 搜索测试异常: {e}")
            return False
    
    def test_new_session(self):
        """测试新会话功能"""
        print("测试新会话功能...")
        try:
            response = requests.post(f"{self.base_url}/api/new_session", 
                                   timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    print("✓ 新会话功能正常")
                    print(f"  会话总结: {result.get('summary', '')[:100]}...")
                    return True
                else:
                    print(f"✗ 新会话功能失败: {result.get('error')}")
                    return False
            else:
                print(f"✗ 新会话请求失败: {response.status_code}")
                return False
        except Exception as e:
            print(f"✗ 新会话测试异常: {e}")
            return False
    
    def test_stats(self):
        """测试统计功能"""
        print("测试统计功能...")
        try:
            response = requests.get(f"{self.base_url}/api/stats", timeout=5)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    stats = result.get('stats', {})
                    print("✓ 统计功能正常")
                    print(f"  长期记忆: {stats.get('long_term_count', 0)}")
                    print(f"  临时记忆: {stats.get('temp_count', 0)}")
                    print(f"  总关键词: {stats.get('total_keywords', 0)}")
                    return True
                else:
                    print(f"✗ 统计功能失败: {result.get('error')}")
                    return False
            else:
                print(f"✗ 统计请求失败: {response.status_code}")
                return False
        except Exception as e:
            print(f"✗ 统计测试异常: {e}")
            return False
    
    def test_automated_test(self):
        """测试自动化测试功能"""
        print("测试自动化测试功能...")
        try:
            response = requests.post(f"{self.base_url}/api/test", timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    print("✓ 自动化测试功能正常")
                    print(f"  测试消息: {result.get('message', '')}")
                    return True
                else:
                    print(f"✗ 自动化测试功能失败: {result.get('error')}")
                    return False
            else:
                print(f"✗ 自动化测试请求失败: {response.status_code}")
                return False
        except Exception as e:
            print(f"✗ 自动化测试异常: {e}")
            return False
    
    def run_all_tests(self):
        """运行所有测试"""
        print("=" * 50)
        print("开始系统测试")
        print("=" * 50)
        
        tests = [
            ("健康检查", self.test_health),
            ("聊天功能", self.test_chat),
            ("搜索功能", self.test_search),
            ("新会话功能", self.test_new_session),
            ("统计功能", self.test_stats),
            ("自动化测试", self.test_automated_test)
        ]
        
        passed = 0
        total = len(tests)
        
        for test_name, test_func in tests:
            print(f"\n--- {test_name} ---")
            if test_func():
                passed += 1
            time.sleep(1)  # 避免请求过快
        
        print("\n" + "=" * 50)
        print(f"测试完成: {passed}/{total} 通过")
        print("=" * 50)
        
        if passed == total:
            print("🎉 所有测试通过！系统运行正常。")
        else:
            print("⚠️ 部分测试失败，请检查系统状态。")
        
        return passed == total

def main():
    """主函数"""
    print("AI长期存储系统测试工具")
    print("请确保系统已启动 (python start.py)")
    print()
    
    # 等待用户确认
    input("按回车键开始测试...")
    
    tester = SystemTester()
    success = tester.run_all_tests()
    
    if success:
        print("\n✓ 系统测试完成，所有功能正常！")
    else:
        print("\n✗ 系统测试发现问题，请检查日志。")

if __name__ == "__main__":
    main()





























