import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent / "信息搜索" / "DeepResearchAgent"))
sys.path.append(str(Path(__file__).parent / "信息搜索" / "Perplexica搜索"))

print("测试DeepResearch...")
from deep_research import DeepResearchAgent
result = DeepResearchAgent().research("Python", depth="medium")
print(f"成功: {result.get('success')}")
print(f"结果数: {len(result.get('results', []))}")
if result.get('results'):
    for i, r in enumerate(result['results'][:3]):
        print(f"  [{i+1}] {r.get('title', 'N/A')}")
        print(f"      URL: {r.get('url', 'NO URL')}")

print("\n测试Perplexica...")
from perplexica_search import PerplexicaSearcher
result = PerplexicaSearcher().search("Python", mode="standard")
print(f"成功: {result.get('success')}")
print(f"结果数: {len(result.get('results', []))}")
if result.get('results'):
    for i, r in enumerate(result['results'][:3]):
        print(f"  [{i+1}] {r.get('title', 'N/A')}")
        print(f"      URL: {r.get('url', 'NO URL')}")

input("\n按回车退出...")
