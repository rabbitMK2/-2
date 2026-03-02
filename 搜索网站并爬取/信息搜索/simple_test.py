#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化的测试应用
"""

from flask import Flask, render_template_string
import os

app = Flask(__name__)

# 简单的HTML模板
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>信息搜索测试平台</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .header {
            text-align: center;
            margin-bottom: 30px;
        }
        .search-box {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }
        .search-input {
            flex: 1;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 5px;
        }
        .search-btn {
            padding: 10px 20px;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        .status {
            background: #e9ecef;
            padding: 15px;
            border-radius: 5px;
            margin: 10px 0;
        }
        .success {
            background: #d4edda;
            color: #155724;
        }
        .error {
            background: #f8d7da;
            color: #721c24;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 信息搜索测试平台</h1>
            <p>测试 Arxiv搜索MCP、DeepResearchAgent、Perplexica搜索 三个开源项目</p>
        </div>
        
        <div class="search-box">
            <input type="text" id="searchInput" class="search-input" placeholder="输入搜索关键词..." />
            <button onclick="performSearch()" class="search-btn">搜索</button>
        </div>
        
        <div class="status success">
            <h3>✅ 应用状态</h3>
            <p>Flask应用已成功启动！</p>
            <p>当前时间: <span id="currentTime"></span></p>
        </div>
        
        <div id="results"></div>
    </div>

    <script>
        // 显示当前时间
        document.getElementById('currentTime').textContent = new Date().toLocaleString();
        
        // 搜索功能
        function performSearch() {
            const query = document.getElementById('searchInput').value;
            if (!query) {
                alert('请输入搜索关键词');
                return;
            }
            
            const results = document.getElementById('results');
            results.innerHTML = `
                <div class="status">
                    <h3>搜索结果</h3>
                    <p>搜索关键词: <strong>${query}</strong></p>
                    <p>这是模拟搜索结果，实际使用时需要集成真实的搜索工具。</p>
                </div>
            `;
        }
        
        // 回车键搜索
        document.getElementById('searchInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                performSearch();
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/status')
def api_status():
    return {
        "status": "success",
        "message": "应用运行正常",
        "projects": {
            "arxiv_mcp": {"status": "已就绪"},
            "deep_research": {"status": "已就绪"},
            "perplexica": {"status": "已就绪"}
        }
    }

if __name__ == '__main__':
    print("启动简化版信息搜索测试前端...")
    print("访问地址: http://localhost:5000")
    print("按 Ctrl+C 停止服务")
    
    try:
        app.run(debug=True, host='127.0.0.1', port=5000)
    except Exception as e:
        print(f"启动失败: {e}")
        print("请检查端口5000是否被占用")
