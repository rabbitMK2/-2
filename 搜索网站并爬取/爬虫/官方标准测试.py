#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
按照官方文档的标准测试
严格按照开源项目开发者的使用方式
"""

import asyncio

async def test_official_way():
    """按照官方文档的标准测试"""
    try:
        # 按照官方文档导入
        from crawl4ai import *
        
        print("✅ Crawl4AI 导入成功")
        
        # 按照官方文档使用
        async with AsyncWebCrawler() as crawler:
            print("🌐 浏览器实例创建成功")
            
            # 按照官方文档爬取
            result = await crawler.arun(
                url="https://www.nbcnews.com/business",
            )
            
            print("✅ 爬取成功!")
            print(f"结果类型: {type(result)}")
            print(f"Markdown长度: {len(result.markdown) if result.markdown else 0}")
            print(f"Markdown预览: {result.markdown[:200] if result.markdown else '无内容'}...")
            
            return True
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

async def test_simple_url():
    """测试简单URL"""
    try:
        from crawl4ai import *
        
        print("\n🔍 测试简单URL...")
        
        async with AsyncWebCrawler() as crawler:
            # 测试简单URL
            result = await crawler.arun(
                url="https://httpbin.org/html",
            )
            
            print("✅ 简单URL爬取成功!")
            print(f"Markdown长度: {len(result.markdown) if result.markdown else 0}")
            
            return True
            
    except Exception as e:
        print(f"❌ 简单URL测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

async def test_problematic_url():
    """测试有问题的URL"""
    try:
        from crawl4ai import *
        
        print("\n🔍 测试有问题的URL...")
        
        async with AsyncWebCrawler() as crawler:
            # 测试有问题的URL
            result = await crawler.arun(
                url="https://blog.csdn.net/u014390502/article/details/153312146",
            )
            
            print("✅ 问题URL爬取成功!")
            print(f"Markdown长度: {len(result.markdown) if result.markdown else 0}")
            
            return True
            
    except Exception as e:
        print(f"❌ 问题URL测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

async def main():
    """主测试函数"""
    print("🧪 按照官方文档的标准测试")
    print("=" * 50)
    
    # 执行测试
    tests = [
        ("官方标准测试", test_official_way),
        ("简单URL测试", test_simple_url),
        ("问题URL测试", test_problematic_url)
    ]
    
    results = {}
    for test_name, test_func in tests:
        try:
            result = test_func()
            results[test_name] = await result
        except Exception as e:
            print(f"❌ {test_name}失败: {e}")
            results[test_name] = False
    
    # 总结
    print("\n" + "=" * 50)
    print("📊 测试结果总结")
    print("=" * 50)
    
    for test_name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name:12}: {status}")
    
    total_tests = len(results)
    passed_tests = sum(1 for result in results.values() if result)
    
    print(f"\n总测试数: {total_tests}")
    print(f"通过测试: {passed_tests}")
    print(f"失败测试: {total_tests - passed_tests}")
    
    if passed_tests == total_tests:
        print("\n🎉 所有测试通过！官方方式工作正常")
    else:
        print(f"\n⚠️ 有 {total_tests - passed_tests} 项测试失败")
    
    print("=" * 50)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⏹️ 测试被用户中断")
    except Exception as e:
        print(f"\n\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
