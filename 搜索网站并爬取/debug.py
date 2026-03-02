import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent / "信息搜索" / "DeepResearchAgent"))
sys.path.append(str(Path(__file__).parent / "信息搜索" / "Perplexica搜索"))

print("="*60)
print("测试DeepResearch")
print("="*60)
try:
    from deep_research import DeepResearchAgent
    agent = DeepResearchAgent()
    result = agent.research("Python programming", depth="medium")
    
    print(f"成功: {result.get('success')}")
    print(f"结果数量: {len(result.get('results', []))}")
    
    if result.get('results'):
        for i, r in enumerate(result['results'][:3]):
            print(f"\n结果 {i+1}:")
            print(f"  标题: {r.get('title', 'N/A')}")
            print(f"  URL: {r.get('url', 'NO URL')}")
            print(f"  有URL: {'url' in r}")
    else:
        print("没有结果！")
        
except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60)
print("测试Perplexica")
print("="*60)
try:
    from perplexica_search import PerplexicaSearcher
    searcher = PerplexicaSearcher()
    result = searcher.search("Python programming", mode="standard")
    
    print(f"成功: {result.get('success')}")
    print(f"结果数量: {len(result.get('results', []))}")
    
    if result.get('results'):
        for i, r in enumerate(result['results'][:3]):
            print(f"\n结果 {i+1}:")
            print(f"  标题: {r.get('title', 'N/A')}")
            print(f"  URL: {r.get('url', 'NO URL')}")
            print(f"  有URL: {'url' in r}")
    else:
        print("没有结果！")
        
except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60)
print("测试DuckDuckGo直接访问")
print("="*60)
try:
    import requests
    from bs4 import BeautifulSoup
    import urllib.parse
    
    query = "Python"
    url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"
    print(f"URL: {url}")
    
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    response = requests.get(url, headers=headers, timeout=10)
    print(f"状态码: {response.status_code}")
    
    soup = BeautifulSoup(response.text, 'html.parser')
    results = soup.find_all('div', class_='result')
    print(f"找到 {len(results)} 个结果")
    
    for i, item in enumerate(results[:3]):
        title_elem = item.find('a', class_='result__a')
        if title_elem:
            print(f"\n结果 {i+1}:")
            print(f"  标题: {title_elem.get_text().strip()}")
            print(f"  URL: {title_elem.get('href', 'NO HREF')}")
        
except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()

input("\n按回车退出...")
