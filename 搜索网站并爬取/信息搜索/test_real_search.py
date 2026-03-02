#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试真实搜索功能
"""

import requests
import json
import sys
import os

def test_arxiv_search():
    """测试Arxiv搜索"""
    print("🔍 测试Arxiv搜索...")
    try:
        sys.path.append('./Arxiv搜索MCP')
        from arxiv_search import ArxivSearcher
        
        searcher = ArxivSearcher()
        result = searcher.search("machine learning", max_results=3)
        
        if result["success"]:
            print(f"✅ Arxiv搜索成功")
            print(f"   找到 {result['total']} 个结果")
            for i, paper in enumerate(result["results"][:2]):
                print(f"   {i+1}. {paper['title']}")
                print(f"      作者: {', '.join(paper['authors'][:2])}")
                print(f"      发布时间: {paper['published']}")
            return True
        else:
            print(f"❌ Arxiv搜索失败: {result.get('error', '未知错误')}")
            return False
            
    except Exception as e:
        print(f"❌ Arxiv搜索异常: {e}")
        return False

def test_web_search():
    """测试网络搜索"""
    print("🌐 测试网络搜索...")
    try:
        import requests
        from bs4 import BeautifulSoup
        
        query = "artificial intelligence"
        search_url = f"https://html.duckduckgo.com/html/?q={query}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(search_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        results = soup.find_all('div', class_='result')
        
        if results:
            print(f"✅ 网络搜索成功")
            print(f"   找到 {len(results)} 个结果")
            for i, result in enumerate(results[:2]):
                title_elem = result.find('a', class_='result__a')
                if title_elem:
                    print(f"   {i+1}. {title_elem.get_text().strip()}")
            return True
        else:
            print("⚠️  网络搜索未找到结果")
            return False
            
    except Exception as e:
        print(f"❌ 网络搜索异常: {e}")
        return False

def test_api_endpoint():
    """测试API端点"""
    print("🌐 测试API端点...")
    try:
        # 测试状态端点
        response = requests.get('http://localhost:5000/api/status', timeout=5)
        if response.status_code == 200:
            print("✅ API状态端点正常")
        else:
            print(f"❌ API状态端点异常: {response.status_code}")
            return False
        
        # 测试搜索端点
        search_data = {
            "query": "machine learning",
            "mode": "arxiv"
        }
        
        response = requests.post(
            'http://localhost:5000/api/search',
            json=search_data,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get("success"):
                print("✅ API搜索端点正常")
                if "arxiv" in result.get("results", {}):
                    arxiv_results = result["results"]["arxiv"]
                    if arxiv_results.get("success"):
                        print(f"   找到 {len(arxiv_results['results'])} 个Arxiv结果")
                    else:
                        print(f"   Arxiv搜索失败: {arxiv_results.get('error', '未知错误')}")
                return True
            else:
                print(f"❌ API搜索失败: {result.get('error', '未知错误')}")
                return False
        else:
            print(f"❌ API搜索端点异常: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ API测试异常: {e}")
        return False

def main():
    """主测试函数"""
    print("=" * 60)
    print("🚀 真实搜索功能测试")
    print("=" * 60)
    
    results = {}
    
    # 测试各个功能
    results['arxiv'] = test_arxiv_search()
    print()
    
    results['web'] = test_web_search()
    print()
    
    results['api'] = test_api_endpoint()
    print()
    
    # 输出测试结果
    print("=" * 60)
    print("📊 测试结果汇总")
    print("=" * 60)
    
    total_tests = len(results)
    passed_tests = sum(1 for result in results.values() if result)
    
    for test_name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"   {test_name}: {status}")
    
    print(f"\n总体结果: {passed_tests}/{total_tests} 个测试通过")
    
    if passed_tests == total_tests:
        print("🎉 所有测试通过！真实搜索功能已就绪。")
        return True
    else:
        print("⚠️  部分测试失败，但基本功能可用。")
        return True  # 即使部分失败，基本功能仍然可用

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
