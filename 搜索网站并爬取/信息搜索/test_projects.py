#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试脚本 - 验证三个搜索项目是否可用
"""

import sys
import os
import json
import traceback

def test_arxiv_search():
    """测试Arxiv搜索项目"""
    print("🔍 测试 Arxiv搜索MCP...")
    try:
        sys.path.append('./Arxiv搜索MCP')
        from arxiv_search import ArxivSearcher
        
        searcher = ArxivSearcher()
        result = searcher.search("machine learning", max_results=3)
        
        if result["success"]:
            print(f"✅ Arxiv搜索MCP 测试成功")
            print(f"   找到 {result['total']} 个结果")
            return True
        else:
            print(f"❌ Arxiv搜索MCP 测试失败: {result.get('error', '未知错误')}")
            return False
            
    except ImportError as e:
        print(f"⚠️  Arxiv搜索MCP 模块导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ Arxiv搜索MCP 测试异常: {e}")
        traceback.print_exc()
        return False

def test_deep_research():
    """测试深度研究项目"""
    print("🧠 测试 DeepResearchAgent...")
    try:
        sys.path.append('./DeepResearchAgent')
        from deep_research import DeepResearchAgent
        
        agent = DeepResearchAgent()
        result = agent.research("artificial intelligence", depth="medium")
        
        if result["success"]:
            print(f"✅ DeepResearchAgent 测试成功")
            print(f"   生成了 {len(result['results'])} 个研究结果")
            return True
        else:
            print(f"❌ DeepResearchAgent 测试失败: {result.get('error', '未知错误')}")
            return False
            
    except ImportError as e:
        print(f"⚠️  DeepResearchAgent 模块导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ DeepResearchAgent 测试异常: {e}")
        traceback.print_exc()
        return False

def test_perplexica_search():
    """测试Perplexica搜索项目"""
    print("🔎 测试 Perplexica搜索...")
    try:
        sys.path.append('./Perplexica搜索')
        from perplexica_search import PerplexicaSearcher
        
        searcher = PerplexicaSearcher()
        result = searcher.search("quantum computing", mode="advanced")
        
        if result["success"]:
            print(f"✅ Perplexica搜索 测试成功")
            print(f"   找到 {result['total']} 个结果")
            return True
        else:
            print(f"❌ Perplexica搜索 测试失败: {result.get('error', '未知错误')}")
            return False
            
    except ImportError as e:
        print(f"⚠️  Perplexica搜索 模块导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ Perplexica搜索 测试异常: {e}")
        traceback.print_exc()
        return False

def test_frontend_integration():
    """测试前端集成"""
    print("🌐 测试前端集成...")
    try:
        from search_frontend import SearchManager
        
        manager = SearchManager()
        
        # 测试Arxiv搜索
        arxiv_result = manager.search_arxiv("test query", 3)
        print(f"   Arxiv搜索: {'✅' if arxiv_result['success'] else '❌'}")
        
        # 测试深度研究
        deep_result = manager.search_deep_research("test query", 3)
        print(f"   深度研究: {'✅' if deep_result['success'] else '❌'}")
        
        # 测试Perplexica搜索
        perplexica_result = manager.search_perplexica("test query", 3)
        print(f"   Perplexica搜索: {'✅' if perplexica_result['success'] else '❌'}")
        
        return True
        
    except Exception as e:
        print(f"❌ 前端集成测试失败: {e}")
        traceback.print_exc()
        return False

def main():
    """主测试函数"""
    print("=" * 60)
    print("🚀 信息搜索测试平台 - 项目验证")
    print("=" * 60)
    
    results = {}
    
    # 测试各个项目
    results['arxiv'] = test_arxiv_search()
    print()
    
    results['deep'] = test_deep_research()
    print()
    
    results['perplexica'] = test_perplexica_search()
    print()
    
    results['frontend'] = test_frontend_integration()
    print()
    
    # 输出测试结果
    print("=" * 60)
    print("📊 测试结果汇总")
    print("=" * 60)
    
    total_tests = len(results)
    passed_tests = sum(1 for result in results.values() if result)
    
    for project, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"   {project}: {status}")
    
    print(f"\n总体结果: {passed_tests}/{total_tests} 个测试通过")
    
    if passed_tests == total_tests:
        print("🎉 所有测试通过！系统已准备就绪。")
        return True
    else:
        print("⚠️  部分测试失败，请检查相关项目。")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
