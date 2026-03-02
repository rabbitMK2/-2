import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent / "信息搜索" / "Arxiv搜索MCP"))
sys.path.append(str(Path(__file__).parent / "信息搜索" / "DeepResearchAgent"))
sys.path.append(str(Path(__file__).parent / "信息搜索" / "Perplexica搜索"))

from arxiv_search import ArxivSearcher
from deep_research import DeepResearchAgent
from perplexica_search import PerplexicaSearcher

query = "Python"

print("Arxiv搜索:")
r1 = ArxivSearcher().search(query, max_results=2)
print(f"  结果数: {len(r1.get('results', []))}")
if r1.get('results'):
    print(f"  第一个URL: {r1['results'][0]['url']}")

print("\nDeepResearch搜索:")
r2 = DeepResearchAgent().research(query, depth="medium")
print(f"  结果数: {len(r2.get('results', []))}")
if r2.get('results'):
    print(f"  第一个URL: {r2['results'][0].get('url', 'NO URL')}")

print("\nPerplexica搜索:")
r3 = PerplexicaSearcher().search(query, mode="standard")
print(f"  结果数: {len(r3.get('results', []))}")
if r3.get('results'):
    print(f"  第一个URL: {r3['results'][0].get('url', 'NO URL')}")

print("\n现在运行 启动.bat 测试完整功能")
input("按回车退出...")
