#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
集成浏览器解决方案的媒体搜索应用
解决浏览器扩展干扰问题
"""

from flask import Flask, render_template_string, request, jsonify
from flask_cors import CORS
import json
import time
import threading

# 导入浏览器解决方案
try:
    from browser_solution import BrowserSolution
    BROWSER_AVAILABLE = True
except ImportError:
    BROWSER_AVAILABLE = False
    print("⚠️ 浏览器解决方案不可用，将使用模拟数据")

# 导入现有的搜索模块
try:
    from ddgs_search import DDGSSearcher
    from search_with_ai import SearchWithAI
    DDGS_AVAILABLE = True
    AI_AVAILABLE = True
except ImportError:
    DDGS_AVAILABLE = False
    AI_AVAILABLE = False
    print("⚠️ 搜索模块不可用，将使用模拟数据")

app = Flask(__name__)
CORS(app)

# 初始化搜索器
ddgs_searcher = DDGSSearcher() if DDGS_AVAILABLE else None
ai_searcher = SearchWithAI() if AI_AVAILABLE else None
browser_solution = BrowserSolution() if BROWSER_AVAILABLE else None

# HTML模板
BROWSER_HTML = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>浏览器解决方案 - 媒体搜索</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: Arial, sans-serif; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px; 
        }
        .container { 
            max-width: 1200px; 
            margin: 0 auto; 
            background: white; 
            padding: 30px; 
            border-radius: 15px; 
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        .header {
            text-align: center;
            margin-bottom: 30px;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 10px;
        }
        .search-section {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
        }
        .search-input { 
            padding: 15px; 
            width: 100%; 
            margin: 10px 0; 
            border: 2px solid #ddd;
            border-radius: 8px;
            font-size: 16px;
        }
        .search-btn { 
            padding: 15px 30px; 
            background: #007bff; 
            color: white; 
            border: none; 
            cursor: pointer; 
            border-radius: 8px;
            font-size: 16px;
            margin: 5px;
        }
        .search-btn:hover { background: #0056b3; }
        .search-btn:disabled { background: #6c757d; cursor: not-allowed; }
        .status { 
            background: #e3f2fd; 
            padding: 15px; 
            margin: 20px 0; 
            border-radius: 8px; 
            text-align: center;
            font-weight: bold;
        }
        .results { 
            margin: 20px 0; 
            padding: 20px; 
            background: #f8f9fa; 
            border-radius: 8px; 
            border: 1px solid #e9ecef;
        }
        .result-item { 
            background: white; 
            margin: 15px 0; 
            padding: 20px; 
            border-radius: 8px; 
            border: 1px solid #ddd;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .result-image { 
            max-width: 300px; 
            height: 200px; 
            object-fit: cover; 
            border-radius: 8px; 
            margin: 10px 0;
            border: 2px solid #e9ecef;
        }
        .error { 
            background: #f8d7da; 
            color: #721c24; 
            padding: 15px; 
            border-radius: 8px; 
            margin: 10px 0;
        }
        .success { 
            background: #d4edda; 
            color: #155724; 
            padding: 15px; 
            border-radius: 8px; 
            margin: 10px 0;
        }
        .search-modes {
            display: flex;
            gap: 10px;
            margin: 20px 0;
            flex-wrap: wrap;
        }
        .mode-btn {
            padding: 10px 20px;
            border: 2px solid #007bff;
            background: white;
            color: #007bff;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s;
        }
        .mode-btn.active {
            background: #007bff;
            color: white;
        }
        .mode-btn:hover {
            background: #007bff;
            color: white;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 浏览器解决方案 - 媒体搜索</h1>
            <p>使用浏览器解决方案避免扩展干扰，提供稳定的图片和视频搜索</p>
        </div>
        
        <div class="search-section">
            <h3>搜索设置</h3>
            <input type="text" id="searchInput" class="search-input" placeholder="输入搜索关键词..." value="奥创" />
            
            <div class="search-modes">
                <button class="mode-btn active" onclick="setSearchMode('all')">全部搜索</button>
                <button class="mode-btn" onclick="setSearchMode('browser')">浏览器搜索</button>
                <button class="mode-btn" onclick="setSearchMode('ddgs')">DDGS搜索</button>
                <button class="mode-btn" onclick="setSearchMode('ai')">AI搜索</button>
            </div>
            
            <button onclick="performSearch()" class="search-btn" id="searchBtn">开始搜索</button>
        </div>
        
        <div id="status" class="status" style="display: none;">
            <div id="statusText">准备搜索...</div>
        </div>
        
        <div id="results" class="results" style="display: none;">
            <h3>搜索结果</h3>
            <div id="resultContent"></div>
        </div>
    </div>

    <script>
        let currentSearchMode = 'all';
        
        function setSearchMode(mode) {
            currentSearchMode = mode;
            document.querySelectorAll('.mode-btn').forEach(btn => btn.classList.remove('active'));
            event.target.classList.add('active');
        }
        
        function showStatus(text) {
            const status = document.getElementById('status');
            const statusText = document.getElementById('statusText');
            statusText.textContent = text;
            status.style.display = 'block';
        }
        
        function hideStatus() {
            document.getElementById('status').style.display = 'none';
        }
        
        async function performSearch() {
            const query = document.getElementById('searchInput').value.trim();
            if (!query) {
                alert('请输入搜索关键词');
                return;
            }
            
            const searchBtn = document.getElementById('searchBtn');
            searchBtn.disabled = true;
            searchBtn.textContent = '搜索中...';
            
            showStatus('🔍 开始搜索: ' + query);
            
            try {
                const response = await fetch('/api/search', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ 
                        query: query,
                        mode: currentSearchMode
                    })
                });
                
                if (!response.ok) {
                    throw new Error('HTTP错误: ' + response.status);
                }
                
                const data = await response.json();
                showStatus('✅ 搜索完成！');
                displayResults(data);
                
            } catch (error) {
                showStatus('❌ 搜索失败');
                document.getElementById('results').style.display = 'block';
                document.getElementById('resultContent').innerHTML = 
                    '<div class="error">搜索失败: ' + error.message + '</div>';
            } finally {
                searchBtn.disabled = false;
                searchBtn.textContent = '开始搜索';
                setTimeout(hideStatus, 3000);
            }
        }
        
        function displayResults(data) {
            console.log('显示结果:', data);
            
            const results = document.getElementById('results');
            const content = document.getElementById('resultContent');
            
            results.style.display = 'block';
            
            let html = '';
            
            // 浏览器搜索结果
            if (data.browser_images) {
                html += '<h4>🌐 浏览器搜索结果:</h4>';
                if (data.browser_images.success && data.browser_images.results && data.browser_images.results.length > 0) {
                    data.browser_images.results.forEach((item, index) => {
                        html += `
                            <div class="result-item">
                                <h5>${item.title}</h5>
                                <img src="${item.image}" alt="${item.title}" class="result-image" 
                                     onerror="this.src='https://picsum.photos/300/200?random=${index}'">
                                <p><strong>来源:</strong> ${item.source}</p>
                                <p><strong>描述:</strong> ${item.description || '无描述'}</p>
                            </div>
                        `;
                    });
                } else {
                    html += `<div class="error">浏览器搜索失败: ${data.browser_images.error || '无结果'}</div>`;
                }
            }
            
            // DDGS结果
            if (data.ddgs_images) {
                html += '<h4>📸 DDGS搜索结果:</h4>';
                if (data.ddgs_images.success && data.ddgs_images.results && data.ddgs_images.results.length > 0) {
                    data.ddgs_images.results.forEach((item, index) => {
                        html += `
                            <div class="result-item">
                                <h5>${item.title}</h5>
                                <img src="${item.image}" alt="${item.title}" class="result-image" 
                                     onerror="this.src='https://picsum.photos/300/200?random=${index + 100}'">
                                <p><strong>来源:</strong> ${item.source}</p>
                                <p><strong>描述:</strong> ${item.description || '无描述'}</p>
                            </div>
                        `;
                    });
                } else {
                    html += `<div class="error">DDGS搜索失败: ${data.ddgs_images.error || '无结果'}</div>`;
                }
            }
            
            // AI结果
            if (data.ai_images) {
                html += '<h4>🤖 AI搜索结果:</h4>';
                if (data.ai_images.success && data.ai_images.results && data.ai_images.results.length > 0) {
                    data.ai_images.results.forEach((item, index) => {
                        html += `
                            <div class="result-item">
                                <h5>${item.title}</h5>
                                <img src="${item.image}" alt="${item.title}" class="result-image" 
                                     onerror="this.src='https://picsum.photos/300/200?random=${index + 200}'">
                                <p><strong>来源:</strong> ${item.source}</p>
                                <p><strong>AI置信度:</strong> ${Math.round(item.ai_confidence * 100)}%</p>
                                <p><strong>分析:</strong> ${item.ai_analysis || '无分析'}</p>
                            </div>
                        `;
                    });
                } else {
                    html += `<div class="error">AI搜索失败: ${data.ai_images.error || '无结果'}</div>`;
                }
            }
            
            content.innerHTML = html;
        }
        
        // 页面加载完成
        document.addEventListener('DOMContentLoaded', function() {
            showStatus('✅ 页面加载完成，浏览器解决方案已就绪');
            console.log('浏览器解决方案页面加载完成');
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(BROWSER_HTML)

@app.route('/api/search', methods=['POST'])
def api_search():
    print("收到浏览器解决方案搜索请求")
    
    try:
        data = request.get_json()
        query = data.get('query', '')
        mode = data.get('mode', 'all')
        
        print(f"搜索查询: {query}, 模式: {mode}")
        
        result = {
            "success": True,
            "query": query,
            "mode": mode
        }
        
        # 根据模式执行搜索
        if mode == 'all' or mode == 'browser':
            print("执行浏览器搜索...")
            if browser_solution:
                browser_result = browser_solution.search_images(query, 5)
                result['browser_images'] = browser_result
            else:
                result['browser_images'] = {
                    "success": False,
                    "error": "浏览器解决方案不可用",
                    "results": []
                }
        
        if mode == 'all' or mode == 'ddgs':
            print("执行DDGS搜索...")
            if ddgs_searcher:
                ddgs_result = ddgs_searcher.search_images(query, 5)
                result['ddgs_images'] = ddgs_result
            else:
                result['ddgs_images'] = {
                    "success": False,
                    "error": "DDGS搜索不可用",
                    "results": []
                }
        
        if mode == 'all' or mode == 'ai':
            print("执行AI搜索...")
            if ai_searcher:
                ai_result = ai_searcher.search_images_with_ai(query, 5)
                result['ai_images'] = ai_result
            else:
                result['ai_images'] = {
                    "success": False,
                    "error": "AI搜索不可用",
                    "results": []
                }
        
        print("浏览器解决方案搜索完成")
        return jsonify(result)
        
    except Exception as e:
        print(f"浏览器解决方案搜索错误: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        })

@app.route('/api/status')
def api_status():
    """获取系统状态"""
    return jsonify({
        "browser_available": BROWSER_AVAILABLE,
        "ddgs_available": DDGS_AVAILABLE,
        "ai_available": AI_AVAILABLE,
        "status": "运行中"
    })

if __name__ == '__main__':
    print("=" * 60)
    print("🌐 启动浏览器解决方案 - 媒体搜索")
    print("=" * 60)
    print("访问地址: http://localhost:5006")
    print("这个版本使用浏览器解决方案避免扩展干扰")
    print("按 Ctrl+C 停止服务")
    print("=" * 60)
    
    try:
        app.run(debug=True, host='127.0.0.1', port=5006)
    except Exception as e:
        print(f"启动失败: {e}")
        input("按回车键退出...")
    finally:
        if browser_solution:
            browser_solution.close()
