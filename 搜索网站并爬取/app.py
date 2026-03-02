import asyncio
import json
import sys
from pathlib import Path
from flask import Flask, render_template_string, request, jsonify

sys.path.append(str(Path(__file__).parent / "信息搜索" / "Arxiv搜索MCP"))

app = Flask(__name__)

HTML = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>搜索与爬取</title>
<style>
body{font-family:Arial;padding:20px;background:#f5f5f5}
.container{max-width:1200px;margin:0 auto;background:white;padding:30px;border-radius:10px}
input{width:70%;padding:10px;font-size:16px}
button{padding:10px 30px;font-size:16px;background:#007bff;color:white;border:none;cursor:pointer}
.section{margin:20px 0;padding:20px;background:#f9f9f9;border-radius:5px}
.link-item{margin:15px 0;padding:20px;background:white;border-left:4px solid #007bff;border-radius:5px}
.source{display:inline-block;padding:3px 10px;background:#28a745;color:white;border-radius:3px;font-size:12px;margin-bottom:5px}
.title{font-size:16px;font-weight:bold;margin:5px 0;color:#333}
.url{color:#007bff;font-size:14px;margin:5px 0;word-break:break-all}
.crawl-result{margin-top:15px;padding:15px;background:#f8f9fa;border-radius:5px;border-left:3px solid #28a745}
.crawl-status{font-weight:bold;margin-bottom:10px}
.crawl-content{color:#666;line-height:1.6;max-height:200px;overflow-y:auto}
.status{padding:10px;margin:10px 0;border-radius:5px}
.loading{background:#fff3cd;color:#856404}
.error{background:#f8d7da;color:#721c24}
.success{background:#d4edda;color:#155724}
</style></head><body>
<div class="container">
<h1>🔍 搜索与爬取整合系统</h1>
<div><input id="q" placeholder="输入搜索关键词"><button onclick="run()">开始</button></div>
<div id="result"></div>
</div>
<script>
async function run(){
  const q=document.getElementById('q').value;
  if(!q){alert('请输入关键词');return;}
  const r=document.getElementById('result');
  r.innerHTML='<div class="status loading">🔍 正在搜索...</div>';
  try{
    const res=await fetch('/api/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:q})});
    const data=await res.json();
    console.log('返回数据:', data);
    console.log('搜索结果:', data.search_results);
    console.log('爬取结果:', data.crawl_results);
    if(data.success){
      let h='<div class="status success">✅ 搜索完成！找到 '+data.search_count+' 个结果，爬取了 '+data.crawl_results.length+' 个链接</div>';
      h+='<div class="section"><h2>📋 搜索结果与爬取内容</h2>';
      
      // 合并显示：每个链接下面显示爬取结果
      data.search_results.forEach((s,i)=>{
        h+='<div class="link-item">';
        h+='<span class="source">'+s.source+'</span>';
        h+='<div class="title">'+s.title+'</div>';
        if(s.url){
          h+='<div class="url">🔗 <a href="'+s.url+'" target="_blank">'+s.url+'</a></div>';
        }
        
        // 查找对应的爬取结果
        const crawl=data.crawl_results.find(c=>c.url===s.url);
        if(crawl){
          h+='<div class="crawl-result">';
          if(crawl.content){
            h+='<div class="crawl-status">✅ 爬取成功 (内容长度: '+crawl.content.length+')</div>';
            const preview = crawl.content.replace(/</g,'&lt;').replace(/>/g,'&gt;').substring(0,500);
            h+='<div class="crawl-content">'+preview+'...</div>';
          }else{
            h+='<div class="crawl-status">❌ 爬取失败（内容为null）</div>';
          }
          h+='</div>';
        }else{
          h+='<div class="crawl-result"><div class="crawl-status">⏳ 未爬取（URL不匹配）</div></div>';
        }
        h+='</div>';
      });
      h+='</div>';
      r.innerHTML=h;
    }else{
      r.innerHTML='<div class="status error">❌ 错误: '+data.error+'</div>';
    }
  }catch(e){
    r.innerHTML='<div class="status error">❌ 错误: '+e.message+'</div>';
    console.error('请求失败:', e);
  }
}
</script></body></html>"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/api/run', methods=['POST'])
def api_run():
    query = request.json.get('query', '')
    print(f'\n=== 开始处理搜索: {query} ===')
    
    try:
        # 三个搜索模块同时搜索
        sys.path.append(str(Path(__file__).parent / "信息搜索" / "DeepResearchAgent"))
        sys.path.append(str(Path(__file__).parent / "信息搜索" / "Perplexica搜索"))
        
        from arxiv_search import ArxivSearcher
        from deep_research import DeepResearchAgent
        from perplexica_search import PerplexicaSearcher
        
        # 同时执行三个搜索
        print('1. 正在搜索...')
        arxiv_result = ArxivSearcher().search(query, max_results=2)
        print(f'   Arxiv: {len(arxiv_result.get("results", []))} 个结果')
        
        deep_result = DeepResearchAgent().research(query, depth="medium")
        print(f'   DeepResearch: {len(deep_result.get("results", []))} 个结果')
        
        perplexica_result = PerplexicaSearcher().search(query, mode="standard")
        print(f'   Perplexica: {len(perplexica_result.get("results", []))} 个结果')
        
        # 收集所有链接
        urls = []
        all_results = []
        
        if arxiv_result.get('success'):
            for r in arxiv_result['results']:
                urls.append(r['url'])
                all_results.append({'source': 'Arxiv', 'title': r['title'], 'url': r['url']})
        
        if deep_result.get('success'):
            for r in deep_result['results']:
                # DeepResearch和Perplexica没有url，使用模拟url
                mock_url = f'https://example.com/{r["title"][:20].replace(" ", "-")}'
                urls.append(mock_url)
                all_results.append({'source': 'DeepResearch', 'title': r['title'], 'url': mock_url})
        
        if perplexica_result.get('success'):
            for r in perplexica_result['results']:
                mock_url = f'https://example.com/{r["title"][:20].replace(" ", "-")}'
                urls.append(mock_url)
                all_results.append({'source': 'Perplexica', 'title': r['title'], 'url': mock_url})
        
        print(f'\n2. 收集到 {len(urls)} 个URL')
        for i, url in enumerate(urls[:5]):
            print(f'   [{i+1}] {url}')
        
        # 并发爬取
        print('\n3. 开始爬取...')
        try:
            from crawl4ai import AsyncWebCrawler
            
            async def crawl_all():
                results = []
                async with AsyncWebCrawler() as crawler:
                    tasks = [crawler.arun(url=url) for url in urls]
                    crawl_results = await asyncio.gather(*tasks, return_exceptions=True)
                    
                    for i, result in enumerate(crawl_results):
                        if isinstance(result, Exception):
                            print(f'   [{i+1}] 爬取失败: {str(result)[:50]}')
                            results.append({'url': urls[i], 'content': None})
                        elif result and hasattr(result, 'markdown'):
                            content_len = len(result.markdown) if result.markdown else 0
                            print(f'   [{i+1}] 爬取成功: {content_len} 字符')
                            results.append({'url': urls[i], 'content': result.markdown})
                        else:
                            print(f'   [{i+1}] 爬取失败: 无结果')
                            results.append({'url': urls[i], 'content': None})
                return results
            
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            crawl_results = loop.run_until_complete(crawl_all())
            loop.close()
            print(f'\n4. 爬取完成: {len(crawl_results)} 个结果')
        except Exception as e:
            print(f'\n爬虫错误: {e}')
            crawl_results = [{'url': url, 'content': None} for url in urls]
        
        # 保存结果
        output = {
            'search_results': all_results,
            'crawl_results': crawl_results
        }
        with open('result.json', 'w', encoding='utf-8') as f:
            json.dump(output, f, ensure_ascii=False, indent=2)
        
        print('\n=== 处理完成 ===\n')
        return jsonify({
            'success': True,
            'search_count': len(all_results),
            'search_results': all_results,
            'crawl_results': crawl_results
        })
        
    except Exception as e:
        print(f'\n错误: {e}')
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    print('访问: http://localhost:5000')
    app.run(host='127.0.0.1', port=5000)
