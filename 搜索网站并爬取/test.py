import sys
from pathlib import Path

# 测试搜索模块
sys.path.append(str(Path(__file__).parent / "信息搜索" / "Arxiv搜索MCP"))
sys.path.append(str(Path(__file__).parent / "信息搜索" / "DeepResearchAgent"))
sys.path.append(str(Path(__file__).parent / "信息搜索" / "Perplexica搜索"))

print("测试搜索模块...")

try:
    from arxiv_search import ArxivSearcher
    result = ArxivSearcher().search("machine learning", max_results=2)
    print(f"\nArxiv: {result.get('success')} - {len(result.get('results', []))} 个结果")
    if result.get('results'):
        print(f"第一个结果: {result['results'][0]['title']}")
        print(f"URL: {result['results'][0]['url']}")
except Exception as e:
    print(f"Arxiv错误: {e}")

try:
    from deep_research import DeepResearchAgent
    result = DeepResearchAgent().research("test", depth="medium")
    print(f"\nDeepResearch: {result.get('success')} - {len(result.get('results', []))} 个结果")
    if result.get('results'):
        print(f"第一个结果: {result['results'][0]['title']}")
except Exception as e:
    print(f"DeepResearch错误: {e}")

try:
    from perplexica_search import PerplexicaSearcher
    result = PerplexicaSearcher().search("test", mode="standard")
    print(f"\nPerplexica: {result.get('success')} - {len(result.get('results', []))} 个结果")
    if result.get('results'):
        print(f"第一个结果: {result['results'][0]['title']}")
except Exception as e:
    print(f"Perplexica错误: {e}")

print("\n测试爬虫...")
try:
    import asyncio
    from crawl4ai import AsyncWebCrawler
    
    async def test_crawl():
        async with AsyncWebCrawler() as crawler:
            result = await crawler.arun(url="https://example.com")
            if result and hasattr(result, 'markdown'):
                print(f"爬虫成功: {len(result.markdown)} 字符")
            else:
                print("爬虫失败: 无结果")
    
    asyncio.run(test_crawl())
except Exception as e:
    print(f"爬虫错误: {e}")

input("\n按回车退出...")
