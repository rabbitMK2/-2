import asyncio
import json
import sys
from pathlib import Path
from flask import Flask, render_template_string, request, jsonify

sys.path.append(str(Path(__file__).parent / "信息搜索" / "Arxiv搜索MCP"))
sys.path.append(str(Path(__file__).parent / "信息搜索" / "DeepResearchAgent"))
sys.path.append(str(Path(__file__).parent / "信息搜索" / "Perplexica搜索"))

app = Flask(__name__)

HTML = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>搜索与爬取</title>
<style>
body{font-family:Arial;padding:20px;background:#f5f5f5}
.container{max-width:1200px;margin:0 auto;background:white;padding:30px;border-radius:10px}
input{width:70%;padding:10px;font-size:16px;margin-right:10px}
button{padding:10px 30px;font-size:16px;background:#007bff;color:white;border:none;cursor:pointer;border-radius:5px}
.link-item{margin:20px 0;padding:20px;background:#f9f9f9;border-left:4px solid #007bff;border-radius:5px}
.source{display:inline-block;padding:5px 12px;background:#28a745;color:white;border-radius:3px;font-size:13px;font-weight:bold}
.title{font-size:18px;font-weight:bold;margin:10px 0;color:#333}
.url{color:#007bff;font-size:14px;margin:10px 0;word-break:break-all}
.crawl-box{margin-top:15px;padding:15px;background:white;border:1px solid #ddd;border-radius:5px}
.crawl-status{font-weight:bold;color:#28a745;margin-bottom:10px}
.crawl-content{color:#555;line-height:1.8;max-height:300px;overflow-y:auto;white-space:pre-wrap}
.status{padding:15px;margin:15px 0;border-radius:5px;font-weight:bold}
.loading{background:#fff3cd;color:#856404}
.success{background:#d4edda;color:#155724}
.error{background:#f8d7da;color:#721c24}
</style></head><body>
<div class="container">
<h1>🔍 搜索与爬取整合系统</h1>
<div><input id="q" placeholder="输入搜索关键词"><button onclick="run()">开始搜索</button></div>
<div id="result"></div>
</div>
<script>
async function run(){
  const q=document.getElementById('q').value;
  if(!q){alert('请输入关键词');return;}
  const r=document.getElementById('result');
  r.innerHTML='<div class="status loading">🔍 正在搜索和爬取...</div>';
  try{
    const res=await fetch('/api/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:q})});
    const data=await res.json();
    console.log('返回数据:', data);
    if(data.success){
      let h='<div class="status success">✅ 完成！搜索到 '+data.search_count+' 个结果</div>';
      data.search_results.forEach((s,i)=>{
        h+='<div class="link-item">';
        h+='<span class="source">'+s.source+'</span>';
        h+='<div class="title">'+(i+1)+'. '+s.title+'</div>';
        h+='<div class="url">🔗 '+s.url+'</div>';
        const crawl=data.crawl_results.find(c=>c.url===s.url);
        if(crawl && crawl.content){
          h+='<div class="crawl-box">';
          h+='<div class="crawl-status">✅ 爬取成功 ('+crawl.content.length+' 字符)</div>';
          h+='<div class="crawl-content">'+crawl.content.substring(0,800).replace(/</g,'&lt;').replace(/>/g,'&gt;')+'...</div>';
          h+='</div>';
        }else{
          h+='<div class="crawl-box"><div style="color:#999">⚠️ 未爬取到内容</div></div>';
        }
        h+='</div>';
      });
      r.innerHTML=h;
    }else{
      r.innerHTML='<div class="status error">❌ 错误: '+data.error+'</div>';
    }
  }catch(e){
    r.innerHTML='<div class="status error">❌ 错误: '+e.message+'</div>';
  }
}
</script></body></html>"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/api/run', methods=['POST'])
def api_run():
    query = request.json.get('query', '')
    print(f'\n{"="*60}')
    print(f'搜索关键词: {query}')
    print("="*60)
    
    try:
        from arxiv_search import ArxivSearcher
        from deep_research import DeepResearchAgent
        from perplexica_search import PerplexicaSearcher
        
        # 搜索
        print('\n[1/3] 正在搜索...')
        arxiv_result = ArxivSearcher().search(query, max_results=2)
        deep_result = DeepResearchAgent().research(query, depth="medium")
        perplexica_result = PerplexicaSearcher().search(query, mode="standard")
        
        # 收集结果
        all_results = []
        urls = []
        
        if arxiv_result.get('success'):
            for r in arxiv_result['results']:
                all_results.append({'source': 'Arxiv', 'title': r['title'], 'url': r['url']})
                urls.append(r['url'])
        
        if deep_result.get('success'):
            for r in deep_result['results'][:2]:
                if 'url' in r and r['url']:
                    all_results.append({'source': 'DeepResearch', 'title': r['title'], 'url': r['url']})
                    urls.append(r['url'])
        
        if perplexica_result.get('success'):
            for r in perplexica_result['results'][:2]:
                if 'url' in r and r['url']:
                    all_results.append({'source': 'Perplexica', 'title': r['title'], 'url': r['url']})
                    urls.append(r['url'])
        
        print(f'   找到 {len(all_results)} 个结果')
        
        # 爬取
        print(f'\n[2/3] 正在爬取 {len(urls)} 个链接...')
        from crawl4ai import AsyncWebCrawler
        
        async def crawl_all():
            results = []
            async with AsyncWebCrawler() as crawler:
                for i, url in enumerate(urls):
                    try:
                        result = await crawler.arun(url=url)
                        if result and hasattr(result, 'markdown') and result.markdown:
                            print(f'   [{i+1}/{len(urls)}] ✓ {len(result.markdown)} 字符')
                            results.append({'url': url, 'content': result.markdown})
                        else:
                            print(f'   [{i+1}/{len(urls)}] ✗ 无内容')
                            results.append({'url': url, 'content': None})
                    except Exception as e:
                        print(f'   [{i+1}/{len(urls)}] ✗ {str(e)[:30]}')
                        results.append({'url': url, 'content': None})
            return results
        
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        crawl_results = loop.run_until_complete(crawl_all())
        loop.close()
        
        print(f'\n[3/3] 完成！')
        print("="*60 + "\n")
        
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
    print('\n' + '='*60)
    print('  搜索与爬取整合系统')
    print('='*60)
    print('  访问: http://localhost:5000')
    print('='*60 + '\n')
    app.run(host='127.0.0.1', port=5000, debug=False)
