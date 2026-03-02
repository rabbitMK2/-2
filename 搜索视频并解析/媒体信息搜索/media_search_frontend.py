#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
媒体信息搜索测试前端
用于测试DDGS和Search with AI的图片、视频搜索能力
"""

import os
import sys
import json
import time
from flask import Flask, render_template_string, request, jsonify
from flask_cors import CORS
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# 导入搜索模块
try:
    from ddgs_search import DDGSSearcher
    from search_with_ai import SearchWithAI
    SEARCH_MODULES_AVAILABLE = True
    logger.info("搜索模块导入成功")
except ImportError as e:
    logger.warning(f"搜索模块导入失败: {e}")
    SEARCH_MODULES_AVAILABLE = False

# 初始化搜索器
if SEARCH_MODULES_AVAILABLE:
    try:
        ddgs_searcher = DDGSSearcher()
        ai_searcher = SearchWithAI()
        logger.info("搜索器初始化成功")
    except Exception as e:
        logger.error(f"搜索器初始化失败: {e}")
        SEARCH_MODULES_AVAILABLE = False

# HTML模板
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>媒体信息搜索测试平台</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }
        
        .main-content {
            padding: 30px;
        }
        
        .search-section {
            margin-bottom: 40px;
        }
        
        .search-box {
            display: flex;
            gap: 15px;
            margin-bottom: 20px;
        }
        
        .search-input {
            flex: 1;
            padding: 15px 20px;
            border: 2px solid #e1e5e9;
            border-radius: 10px;
            font-size: 16px;
            transition: border-color 0.3s;
        }
        
        .search-input:focus {
            outline: none;
            border-color: #4facfe;
        }
        
        .search-btn {
            padding: 15px 30px;
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            cursor: pointer;
            transition: transform 0.2s;
        }
        
        .search-btn:hover {
            transform: translateY(-2px);
        }
        
        .search-modes {
            margin-bottom: 30px;
        }
        
        .search-modes h3 {
            color: #333;
            margin-bottom: 15px;
        }
        
        .mode-buttons {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }
        
        .mode-btn {
            padding: 10px 20px;
            background: #f8f9fa;
            border: 2px solid #e1e5e9;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s;
            font-size: 14px;
        }
        
        .mode-btn.active {
            background: #4facfe;
            color: white;
            border-color: #4facfe;
        }
        
        .mode-btn:hover {
            transform: translateY(-2px);
        }
        
        .results-section {
            margin-top: 30px;
        }
        
        .results-header {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 20px;
            text-align: center;
        }
        
        .results-header h2 {
            color: #333;
            margin-bottom: 10px;
        }
        
        .search-result-section {
            margin-bottom: 30px;
            border: 1px solid #e1e5e9;
            border-radius: 10px;
            overflow: hidden;
        }
        
        .search-result-section h3 {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            padding: 15px 20px;
            margin: 0;
            font-size: 1.2em;
        }
        
        .result-stats {
            background: #f8f9fa;
            padding: 10px 20px;
            border-bottom: 1px solid #e1e5e9;
            display: flex;
            gap: 20px;
        }
        
        .stat {
            font-size: 14px;
            color: #666;
            background: white;
            padding: 5px 10px;
            border-radius: 15px;
        }
        
        .result-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            padding: 20px;
        }
        
        .result-item {
            background: white;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            transition: transform 0.2s;
            margin: 10px 0;
            padding: 15px;
            border: 1px solid #ddd;
        }
        
        .result-item:hover {
            transform: translateY(-2px);
        }
        
        .result-image {
            max-width: 200px;
            height: 150px;
            object-fit: cover;
            border-radius: 5px;
            margin: 10px 0;
        }
        
        .result-video {
            width: 100%;
            height: 200px;
            object-fit: cover;
        }
        
        .result-content {
            padding: 15px;
        }
        
        .result-title {
            font-size: 1.1em;
            font-weight: bold;
            color: #333;
            margin-bottom: 10px;
        }
        
        .result-description {
            color: #666;
            line-height: 1.6;
            margin-bottom: 10px;
        }
        
        .result-meta {
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 12px;
            color: #999;
        }
        
        .result-tags {
            display: flex;
            gap: 5px;
            flex-wrap: wrap;
        }
        
        .tag {
            background: #e1e5e9;
            padding: 2px 8px;
            border-radius: 12px;
            font-size: 11px;
        }
        
        .loading {
            text-align: center;
            padding: 40px;
            color: #666;
            font-size: 18px;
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
            padding: 20px;
            border-radius: 10px;
            margin: 10px 0;
        }
        
        @media (max-width: 768px) {
            .search-box {
                flex-direction: column;
            }
            
            .mode-buttons {
                flex-wrap: wrap;
            }
            
            .result-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎬 媒体信息搜索测试平台</h1>
            <p>测试 DDGS分布式搜索 和 Search with AI 的图片、视频搜索能力</p>
        </div>
        
        <div class="main-content">
            <!-- 搜索区域 -->
            <div class="search-section">
                <div class="search-box">
                    <input type="text" id="searchInput" class="search-input" placeholder="输入搜索关键词，如：nature, tutorial, machine learning..." />
                    <button onclick="performSearch()" class="search-btn">🔍 搜索</button>
                </div>
                
                <!-- 搜索模式选择 -->
                <div class="search-modes">
                    <h3>🔍 选择搜索模式</h3>
                    <div class="mode-buttons">
                        <button class="mode-btn active" onclick="setSearchMode('all')">全部搜索</button>
                        <button class="mode-btn" onclick="setSearchMode('ddgs_images')">DDGS图片</button>
                        <button class="mode-btn" onclick="setSearchMode('ddgs_videos')">DDGS视频</button>
                        <button class="mode-btn" onclick="setSearchMode('ai_images')">AI图片</button>
                        <button class="mode-btn" onclick="setSearchMode('ai_videos')">AI视频</button>
                    </div>
                </div>
            </div>
            
            <!-- 搜索状态 -->
            <div id="searchStatus" style="display: none; margin: 20px 0; padding: 15px; background: #e3f2fd; border-radius: 8px; text-align: center;">
                <div id="statusText">搜索中...</div>
                <div id="statusProgress" style="margin-top: 10px;">
                    <div style="width: 100%; background: #f0f0f0; border-radius: 10px; overflow: hidden;">
                        <div id="progressBar" style="height: 20px; background: linear-gradient(90deg, #4facfe, #00f2fe); width: 0%; transition: width 0.3s;"></div>
                    </div>
                </div>
            </div>
            
            <!-- 搜索结果 -->
            <div class="results-section" id="resultsSection" style="display: none;">
                <div id="results"></div>
            </div>
        </div>
    </div>

    <script>
        let currentSearchMode = 'all';
        
        // 设置搜索模式
        function setSearchMode(mode) {
            currentSearchMode = mode;
            document.querySelectorAll('.mode-btn').forEach(btn => btn.classList.remove('active'));
            event.target.classList.add('active');
        }
        
        // 搜索功能
        async function performSearch() {
            const query = document.getElementById('searchInput').value.trim();
            if (!query) {
                alert('请输入搜索关键词');
                return;
            }
            
            console.log('开始搜索:', query, '模式:', currentSearchMode);
            
            // 显示搜索状态
            showSearchStatus('🔍 开始搜索...', 10);
            
            const results = document.getElementById('results');
            results.innerHTML = '<div class="loading">🔍 搜索中，请稍候...</div>';
            
            try {
                console.log('发送搜索请求...');
                updateSearchStatus('📡 发送搜索请求...', 30);
                
                const response = await fetch('/api/search', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        query: query,
                        mode: currentSearchMode
                    })
                });
                
                console.log('收到响应:', response.status);
                updateSearchStatus('📥 收到服务器响应...', 60);
                
                if (!response.ok) {
                    throw new Error(`HTTP错误: ${response.status}`);
                }
                
                const data = await response.json();
                console.log('搜索数据:', data);
                
                updateSearchStatus('📊 处理搜索结果...', 80);
                
                // 立即显示结果，不延迟
                displayResults(data, query);
                hideSearchStatus();
                
            } catch (error) {
                console.error('搜索错误:', error);
                results.innerHTML = `<div class="error">搜索失败: ${error.message}</div>`;
                hideSearchStatus();
            }
        }
        
        // 显示搜索状态
        function showSearchStatus(text, progress) {
            document.getElementById('searchStatus').style.display = 'block';
            document.getElementById('statusText').textContent = text;
            document.getElementById('progressBar').style.width = progress + '%';
        }
        
        // 更新搜索状态
        function updateSearchStatus(text, progress) {
            document.getElementById('statusText').textContent = text;
            document.getElementById('progressBar').style.width = progress + '%';
        }
        
        // 隐藏搜索状态
        function hideSearchStatus() {
            document.getElementById('searchStatus').style.display = 'none';
        }
        
        // 显示搜索结果
        function displayResults(data, query) {
            console.log('显示搜索结果:', data);
            const results = document.getElementById('results');
            
            try {
                // 显示搜索完成状态
                let html = '<div class="success">✅ 搜索完成！</div>';
                
                if (currentSearchMode === 'all') {
                    html += `
                        <div class="results-header">
                            <h2>🔍 搜索结果对比: "${query}"</h2>
                            <p>以下是两个搜索工具的结果对比</p>
                        </div>
                    `;
                    
                    // DDGS图片结果
                    if (data.results && data.results.ddgs_images) {
                        const ddgsResult = data.results.ddgs_images;
                        console.log('DDGS结果:', ddgsResult);
                        html += '<h4>DDGS图片搜索:</h4>';
                        if (ddgsResult.success && ddgsResult.results && ddgsResult.results.length > 0) {
                            ddgsResult.results.forEach((item, index) => {
                                html += `
                                    <div class="result-item">
                                        <h5>${item.title}</h5>
                                        <img src="${item.image}" alt="${item.title}" class="result-image" 
                                             onerror="this.src='https://picsum.photos/200/150?random=${index}'">
                                        <p>来源: ${item.source}</p>
                                    </div>
                                `;
                            });
                        } else {
                            html += `<div class="error">DDGS搜索失败: ${ddgsResult.error || '无结果'}</div>`;
                        }
                    }
                    
                    // AI图片结果
                    if (data.results && data.results.ai_images) {
                        const aiResult = data.results.ai_images;
                        console.log('AI结果:', aiResult);
                        html += '<h4>AI图片搜索:</h4>';
                        if (aiResult.success && aiResult.results && aiResult.results.length > 0) {
                            aiResult.results.forEach((item, index) => {
                                html += `
                                    <div class="result-item">
                                        <h5>${item.title}</h5>
                                        <img src="${item.image}" alt="${item.title}" class="result-image" 
                                             onerror="this.src='https://picsum.photos/200/150?random=${index + 100}'">
                                        <p>来源: ${item.source}</p>
                                        <p>AI置信度: ${Math.round(item.ai_confidence * 100)}%</p>
                                    </div>
                                `;
                            });
                        } else {
                            html += `<div class="error">AI搜索失败: ${aiResult.error || '无结果'}</div>`;
                        }
                    }
                    
                } else {
                    // 单个搜索模式
                    const modeNames = {
                        'ddgs_images': 'DDGS图片搜索',
                        'ddgs_videos': 'DDGS视频搜索',
                        'ai_images': 'AI图片搜索',
                        'ai_videos': 'AI视频搜索'
                    };
                    
                    html += `
                        <div class="results-header">
                            <h2>🔍 ${modeNames[currentSearchMode]} 结果: "${query}"</h2>
                        </div>
                    `;
                    
                    if (data.results && data.results[currentSearchMode]) {
                        const searchResults = data.results[currentSearchMode];
                        if (searchResults.success && searchResults.results && searchResults.results.length > 0) {
                            searchResults.results.forEach((item, index) => {
                                html += `
                                    <div class="result-item">
                                        <h5>${item.title}</h5>
                                        <img src="${item.image}" alt="${item.title}" class="result-image" 
                                             onerror="this.src='https://picsum.photos/200/150?random=${index}'">
                                        <p>来源: ${item.source}</p>
                                        ${item.ai_confidence ? `<p>AI置信度: ${Math.round(item.ai_confidence * 100)}%</p>` : ''}
                                    </div>
                                `;
                            });
                        } else {
                            html += `<div class="error">搜索失败: ${searchResults.error || '无结果'}</div>`;
                        }
                    }
                }
                
                results.innerHTML = html;
                results.style.display = 'block';
                console.log('结果区域已显示');
                
            } catch (error) {
                console.error('显示结果时出错:', error);
                results.innerHTML = `
                    <div class="error">
                        <h3>❌ 显示结果时出错</h3>
                        <p>错误信息: ${error.message}</p>
                        <p>原始数据: ${JSON.stringify(data, null, 2)}</p>
                    </div>
                `;
                results.style.display = 'block';
            }
        }
        
        // 创建搜索区域
        function createSearchSection(title, results, contentType, isEmpty = false) {
            console.log('创建搜索区域:', title, results);
            
            let html = `
                <div class="search-result-section">
                    <h3>${title}</h3>
                    <div class="result-stats">
                        <span class="stat">找到 ${results.results ? results.results.length : 0} 个结果</span>
                        <span class="stat">类型: ${contentType === 'images' ? '图片' : '视频'}</span>
                        ${results.success ? '<span class="stat">状态: 成功</span>' : '<span class="stat" style="color: red;">状态: 失败</span>'}
                    </div>
            `;
            
            if (isEmpty || !results.results || results.results.length === 0) {
                html += `
                    <div class="error">
                        <h4>⚠️ 没有找到结果</h4>
                        <p>${results.error || '搜索未返回任何结果'}</p>
                        <p>可能的原因：</p>
                        <ul>
                            <li>网络连接问题</li>
                            <li>搜索服务暂时不可用</li>
                            <li>查询词过于具体</li>
                        </ul>
                    </div>
                `;
            } else {
                html += '<div class="result-grid">';
                
                try {
                    results.results.forEach((result, index) => {
                        console.log('处理结果:', index, result);
                        if (contentType === 'images') {
                            html += createImageResult(result, index);
                        } else {
                            html += createVideoResult(result, index);
                        }
                    });
                } catch (error) {
                    console.error('处理结果时出错:', error);
                    html += `<div class="error">处理结果时出错: ${error.message}</div>`;
                }
                
                html += '</div>';
            }
            
            html += '</div>';
            return html;
        }
        
        // 创建图片结果
        function createImageResult(result, index) {
            const imageUrl = result.image || result.image_url || result.thumbnail || result.thumbnail_url;
            const fallbackUrl = `https://picsum.photos/300/200?random=${index + 100}`;
            
            return `
                <div class="result-item">
                    <img src="${imageUrl}" 
                         alt="${result.title}" 
                         class="result-image"
                         onerror="this.src='${fallbackUrl}'"
                         onload="console.log('图片加载成功:', this.src)">
                    <div class="result-content">
                        <div class="result-title">${result.title}</div>
                        <div class="result-description">${result.description || result.body || result.ai_analysis || ''}</div>
                        <div class="result-meta">
                            <span>来源: ${result.source || '未知'}</span>
                            ${result.ai_confidence ? `<span>AI置信度: ${Math.round(result.ai_confidence * 100)}%</span>` : ''}
                        </div>
                        ${result.tags ? `
                            <div class="result-tags">
                                ${result.tags.map(tag => `<span class="tag">${tag}</span>`).join('')}
                            </div>
                        ` : ''}
                        <div class="result-url" style="font-size: 12px; color: #666; margin-top: 5px;">
                            图片地址: ${imageUrl}
                        </div>
                    </div>
                </div>
            `;
        }
        
        // 创建视频结果
        function createVideoResult(result, index) {
            return `
                <div class="result-item">
                    <img src="${result.thumbnail || result.thumbnail_url || result.image}" 
                         alt="${result.title}" 
                         class="result-video"
                         onerror="this.src='https://picsum.photos/300/200?random=${index}'">
                    <div class="result-content">
                        <div class="result-title">${result.title}</div>
                        <div class="result-description">${result.description || result.body || ''}</div>
                        <div class="result-meta">
                            <span>来源: ${result.source || '未知'}</span>
                            ${result.duration ? `<span>时长: ${result.duration}</span>` : ''}
                            ${result.ai_confidence ? `<span>AI置信度: ${Math.round(result.ai_confidence * 100)}%</span>` : ''}
                        </div>
                        ${result.tags ? `
                            <div class="result-tags">
                                ${result.tags.map(tag => `<span class="tag">${tag}</span>`).join('')}
                            </div>
                        ` : ''}
                    </div>
                </div>
            `;
        }
        
        // 回车键搜索
        document.getElementById('searchInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                performSearch();
            }
        });
        
        // 显示启动成功消息
        document.addEventListener('DOMContentLoaded', function() {
            const results = document.getElementById('results');
            results.innerHTML = `
                <div class="success">
                    <h3>✅ 媒体信息搜索测试平台已启动！</h3>
                    <p>请选择搜索模式，然后输入关键词开始测试两个搜索工具的图片和视频搜索能力。</p>
                    <p><strong>功能说明:</strong></p>
                    <ul>
                        <li><strong>DDGS搜索:</strong> 分布式全局搜索，支持图片、视频、新闻等</li>
                        <li><strong>AI搜索:</strong> 基于AI的智能搜索，提供更精准的结果</li>
                        <li><strong>全部搜索:</strong> 同时使用两个工具，对比结果</li>
                    </ul>
                </div>
            `;
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/search', methods=['POST'])
def api_search():
    try:
        data = request.get_json()
        query = data.get('query', '')
        mode = data.get('mode', 'all')
        
        logger.info(f"收到搜索请求: query={query}, mode={mode}")
        
        results = {
            "success": True,
            "query": query,
            "results": {}
        }
        
        if not SEARCH_MODULES_AVAILABLE:
            logger.error("搜索模块未正确加载")
            return jsonify({
                "success": False,
                "error": "搜索模块未正确加载",
                "results": {}
            })
        
        if mode == 'all' or mode == 'ddgs_images':
            # DDGS图片搜索
            try:
                logger.info(f"开始DDGS图片搜索: {query}")
                ddgs_image_result = ddgs_searcher.search_images(query, max_results=5)
                logger.info(f"DDGS图片搜索结果: {len(ddgs_image_result.get('results', []))} 个结果")
                results["results"]["ddgs_images"] = ddgs_image_result
            except Exception as e:
                logger.error(f"DDGS图片搜索失败: {e}")
                results["results"]["ddgs_images"] = {
                    "success": False,
                    "error": str(e),
                    "results": []
                }
        
        if mode == 'all' or mode == 'ddgs_videos':
            # DDGS视频搜索
            try:
                ddgs_video_result = ddgs_searcher.search_videos(query, max_results=5)
                results["results"]["ddgs_videos"] = ddgs_video_result
            except Exception as e:
                results["results"]["ddgs_videos"] = {
                    "success": False,
                    "error": str(e),
                    "results": []
                }
        
        if mode == 'all' or mode == 'ai_images':
            # AI图片搜索
            try:
                ai_image_result = ai_searcher.search_images_with_ai(query, max_results=5)
                results["results"]["ai_images"] = ai_image_result
            except Exception as e:
                results["results"]["ai_images"] = {
                    "success": False,
                    "error": str(e),
                    "results": []
                }
        
        if mode == 'all' or mode == 'ai_videos':
            # AI视频搜索
            try:
                ai_video_result = ai_searcher.search_videos_with_ai(query, max_results=5)
                results["results"]["ai_videos"] = ai_video_result
            except Exception as e:
                results["results"]["ai_videos"] = {
                    "success": False,
                    "error": str(e),
                    "results": []
                }
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": f"搜索过程中发生错误: {str(e)}",
            "results": {}
        })
    
    return jsonify(results)

@app.route('/api/status')
def api_status():
    return jsonify({
        "status": "success",
        "message": "媒体信息搜索平台运行正常",
        "modules": {
            "ddgs": "已就绪" if SEARCH_MODULES_AVAILABLE else "未加载",
            "ai_search": "已就绪" if SEARCH_MODULES_AVAILABLE else "未加载"
        },
        "timestamp": time.time()
    })

if __name__ == '__main__':
    print("=" * 60)
    print("🎬 启动媒体信息搜索测试平台")
    print("=" * 60)
    print("访问地址: http://localhost:5001")
    print("API状态: http://localhost:5001/api/status")
    print("按 Ctrl+C 停止服务")
    print("=" * 60)
    
    try:
        app.run(debug=True, host='127.0.0.1', port=5001)
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        print("请检查端口5001是否被占用")
        input("按回车键退出...")
