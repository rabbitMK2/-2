#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的Crawl4AI测试脚本
用于快速验证修复后的功能
"""

import asyncio
import sys
from pathlib import Path

# 添加Crawl4AI路径
crawl4ai_path = Path(__file__).parent / "Crawl4AI网页爬虫" / "crawl4ai"
if crawl4ai_path.exists():
    sys.path.insert(0, str(crawl4ai_path))

async def test_basic_crawl():
    """测试基本爬取功能"""
    try:
        from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
        print("✅ Crawl4AI 导入成功")
        
        # 配置浏览器
        browser_config = BrowserConfig(
            headless=True,
            verbose=True,
            extra_args=[
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu"
            ]
        )
        
        # 配置爬虫运行参数 - 使用支持的参数
        from crawl4ai import CacheMode
        run_config = CrawlerRunConfig(
            word_count_threshold=10,
            wait_for=2,
            cache_mode=CacheMode.BYPASS,
            exclude_external_links=False
        )
        
        print("🔧 配置创建成功")
        
        async with AsyncWebCrawler(config=browser_config) as crawler:
            print("🌐 浏览器实例创建成功")
            
            # 测试爬取一个简单网页
            result = await crawler.arun("https://httpbin.org/html", config=run_config)
            
            print("✅ 爬取成功!")
            print(f"📄 页面标题: {result.metadata.get('title', '无标题')}")
            print(f"📝 内容长度: {len(result.markdown)} 字符")
            print(f"🔗 链接数量: {len(result.links) if result.links else 0}")
            
            # 检查图片提取
            images = []
            if hasattr(result, 'media') and result.media:
                images = result.media
                print(f"🖼️ 媒体数量: {len(images)}")
            elif hasattr(result, 'images') and result.images:
                images = result.images
                print(f"🖼️ 图片数量: {len(images)}")
            else:
                print("🖼️ 未找到图片信息")
            
            # 显示部分内容
            if result.markdown:
                preview = result.markdown[:200] + "..." if len(result.markdown) > 200 else result.markdown
                print(f"📖 内容预览: {preview}")
            
            return True
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

async def main():
    """主测试函数"""
    print("=" * 50)
    print("🧪 Crawl4AI 简单功能测试")
    print("=" * 50)
    
    success = await test_basic_crawl()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 测试通过！Crawl4AI 工作正常")
        print("现在可以启动Web界面进行测试")
    else:
        print("❌ 测试失败，请检查错误信息")
    print("=" * 50)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⏹️ 测试被用户中断")
    except Exception as e:
        print(f"\n\n❌ 测试过程中发生错误: {e}")
        sys.exit(1)
