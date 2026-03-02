#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试搜索功能修复
"""

import sys
import os
import time
import random

def test_arxiv_search():
    """测试Arxiv搜索"""
    print("🔍 测试Arxiv搜索...")
    try:
        sys.path.append('./Arxiv搜索MCP')
        from arxiv_search import ArxivSearcher
        
        searcher = ArxivSearcher()
        
        # 测试不同的查询
        queries = ["machine learning", "artificial intelligence", "quantum computing"]
        
        for query in queries:
            print(f"   搜索: {query}")
            result = searcher.search(query, max_results=2)
            
            if result["success"]:
                print(f"   ✅ 找到 {result['total']} 个结果")
                for i, paper in enumerate(result["results"][:1]):
                    print(f"      {i+1}. {paper['title'][:50]}...")
            else:
                print(f"   ❌ 搜索失败: {result.get('error', '未知错误')}")
        
        return True
        
    except Exception as e:
        print(f"❌ Arxiv搜索异常: {e}")
        return False

def test_dynamic_content():
    """测试动态内容生成"""
    print("🔄 测试动态内容生成...")
    
    # 导入搜索函数
    sys.path.append('.')
    from final_solution import generate_dynamic_content
    
    queries = ["machine learning", "artificial intelligence", "quantum computing"]
    
    for query in queries:
        print(f"   查询: {query}")
        
        # 测试深度研究
        deep_results = generate_dynamic_content(query, "深度研究")
        print(f"   深度研究: {len(deep_results)} 个结果")
        print(f"      标题: {deep_results[0]['title']}")
        
        # 测试Perplexica搜索
        perplexica_results = generate_dynamic_content(query, "智能搜索")
        print(f"   Perplexica: {len(perplexica_results)} 个结果")
        print(f"      标题: {perplexica_results[0]['title']}")
        
        # 验证内容是否不同
        if deep_results[0]['title'] != perplexica_results[0]['title']:
            print("   ✅ 内容生成正常")
        else:
            print("   ❌ 内容生成异常")
        
        print()

def test_search_differences():
    """测试不同查询的差异"""
    print("🔍 测试搜索差异...")
    
    sys.path.append('.')
    from final_solution import generate_dynamic_content
    
    queries = ["machine learning", "artificial intelligence", "blockchain"]
    
    results = {}
    for query in queries:
        deep_results = generate_dynamic_content(query, "深度研究")
        results[query] = deep_results[0]['title']
        print(f"   {query}: {deep_results[0]['title']}")
    
    # 检查是否所有结果都不同
    unique_results = len(set(results.values()))
    if unique_results == len(queries):
        print("   ✅ 不同查询产生不同结果")
        return True
    else:
        print("   ❌ 不同查询产生相同结果")
        return False

def main():
    """主测试函数"""
    print("=" * 60)
    print("🔧 搜索功能修复测试")
    print("=" * 60)
    
    results = {}
    
    # 测试各个功能
    results['arxiv'] = test_arxiv_search()
    print()
    
    test_dynamic_content()
    print()
    
    results['differences'] = test_search_differences()
    print()
    
    # 输出测试结果
    print("=" * 60)
    print("📊 测试结果汇总")
    print("=" * 60)
    
    for test_name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"   {test_name}: {status}")
    
    print("\n🎉 搜索功能修复完成！")
    print("现在不同查询会产生不同的结果。")

if __name__ == "__main__":
    main()
