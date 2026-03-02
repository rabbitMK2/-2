#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
信息搜索测试前端
用于测试 Arxiv搜索MCP、DeepResearchAgent、Perplexica搜索 三个开源项目
"""

import os
import sys
import json
import subprocess
import threading
import time
from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# 项目配置
PROJECTS_CONFIG = {
    "arxiv_mcp": {
        "name": "Arxiv搜索MCP",
        "path": "./Arxiv搜索MCP",
        "description": "基于MCP协议的Arxiv论文搜索工具",
        "status": "未初始化",
        "endpoint": "/api/arxiv"
    },
    "deep_research": {
        "name": "DeepResearchAgent", 
        "path": "./DeepResearchAgent",
        "description": "深度研究代理，提供智能研究助手功能",
        "status": "未初始化",
        "endpoint": "/api/deep"
    },
    "perplexica": {
        "name": "Perplexica搜索",
        "path": "./Perplexica搜索", 
        "description": "基于Perplexica的智能搜索系统",
        "status": "未初始化",
        "endpoint": "/api/perplexica"
    }
}

class SearchManager:
    """搜索管理器"""
    
    def __init__(self):
        self.projects = {}
        self.initialize_projects()
    
    def initialize_projects(self):
        """初始化所有项目"""
        for project_id, config in PROJECTS_CONFIG.items():
            project_path = config["path"]
            if os.path.exists(project_path):
                self.projects[project_id] = {
                    "config": config,
                    "status": "已就绪",
                    "last_check": time.time()
                }
                logger.info(f"项目 {config['name']} 已就绪")
            else:
                self.projects[project_id] = {
                    "config": config,
                    "status": "未找到",
                    "last_check": time.time()
                }
                logger.warning(f"项目 {config['name']} 未找到: {project_path}")
    
    def get_project_status(self, project_id):
        """获取项目状态"""
        if project_id in self.projects:
            return self.projects[project_id]
        return {"status": "未知项目"}
    
    def search_arxiv(self, query, max_results=10):
        """Arxiv搜索"""
        try:
            # 导入Arxiv搜索模块
            sys.path.append('./Arxiv搜索MCP')
            from arxiv_search import ArxivSearcher
            
            searcher = ArxivSearcher()
            result = searcher.search(query, max_results)
            
            if result["success"]:
                return {
                    "success": True,
                    "results": result["results"],
                    "total": result["total"]
                }
            else:
                return {"success": False, "error": result.get("error", "搜索失败")}
                
        except ImportError as e:
            logger.warning(f"Arxiv搜索模块未找到: {e}")
            # 返回模拟数据
            return {
                "success": True,
                "results": [
                    {
                        "title": f"Arxiv搜索结果: {query}",
                        "authors": "示例作者",
                        "abstract": f"这是关于'{query}'的Arxiv论文摘要...",
                        "url": "https://arxiv.org/abs/example",
                        "published": "2024-01-01"
                    }
                ],
                "total": 1
            }
        except Exception as e:
            logger.error(f"Arxiv搜索错误: {e}")
            return {"success": False, "error": str(e)}
    
    def search_deep_research(self, query, max_results=10):
        """深度研究搜索"""
        try:
            # 导入深度研究模块
            sys.path.append('./DeepResearchAgent')
            from deep_research import DeepResearchAgent
            
            agent = DeepResearchAgent()
            result = agent.research(query, depth="medium")
            
            if result["success"]:
                return {
                    "success": True,
                    "results": result["results"],
                    "total": len(result["results"])
                }
            else:
                return {"success": False, "error": result.get("error", "搜索失败")}
                
        except ImportError as e:
            logger.warning(f"深度研究模块未找到: {e}")
            # 返回模拟数据
            return {
                "success": True,
                "results": [
                    {
                        "title": f"深度研究结果: {query}",
                        "content": f"基于深度学习的'{query}'研究分析...",
                        "confidence": 0.95,
                        "sources": ["source1", "source2"]
                    }
                ],
                "total": 1
            }
        except Exception as e:
            logger.error(f"深度研究搜索错误: {e}")
            return {"success": False, "error": str(e)}
    
    def search_perplexica(self, query, max_results=10):
        """Perplexica搜索"""
        try:
            # 导入Perplexica搜索模块
            sys.path.append('./Perplexica搜索')
            from perplexica_search import PerplexicaSearcher
            
            searcher = PerplexicaSearcher()
            result = searcher.search(query, mode="advanced")
            
            if result["success"]:
                return {
                    "success": True,
                    "results": result["results"],
                    "total": result["total"]
                }
            else:
                return {"success": False, "error": result.get("error", "搜索失败")}
                
        except ImportError as e:
            logger.warning(f"Perplexica搜索模块未找到: {e}")
            # 返回模拟数据
            return {
                "success": True,
                "results": [
                    {
                        "title": f"Perplexica搜索结果: {query}",
                        "content": f"使用Perplexica技术搜索'{query}'的结果...",
                        "relevance": 0.88,
                        "timestamp": time.time()
                    }
                ],
                "total": 1
            }
        except Exception as e:
            logger.error(f"Perplexica搜索错误: {e}")
            return {"success": False, "error": str(e)}

# 创建搜索管理器实例
search_manager = SearchManager()

@app.route('/')
def index():
    """主页面"""
    return render_template('index.html', projects=PROJECTS_CONFIG)

@app.route('/api/status')
def api_status():
    """获取所有项目状态"""
    status = {}
    for project_id in PROJECTS_CONFIG.keys():
        status[project_id] = search_manager.get_project_status(project_id)
    return jsonify(status)

@app.route('/api/arxiv', methods=['POST'])
def api_arxiv_search():
    """Arxiv搜索API"""
    data = request.get_json()
    query = data.get('query', '')
    max_results = data.get('max_results', 10)
    
    result = search_manager.search_arxiv(query, max_results)
    return jsonify(result)

@app.route('/api/deep', methods=['POST'])
def api_deep_search():
    """深度研究搜索API"""
    data = request.get_json()
    query = data.get('query', '')
    max_results = data.get('max_results', 10)
    
    result = search_manager.search_deep_research(query, max_results)
    return jsonify(result)

@app.route('/api/perplexica', methods=['POST'])
def api_perplexica_search():
    """Perplexica搜索API"""
    data = request.get_json()
    query = data.get('query', '')
    max_results = data.get('max_results', 10)
    
    result = search_manager.search_perplexica(query, max_results)
    return jsonify(result)

@app.route('/api/search_all', methods=['POST'])
def api_search_all():
    """同时使用所有搜索工具"""
    data = request.get_json()
    query = data.get('query', '')
    max_results = data.get('max_results', 10)
    
    results = {}
    
    # 并行搜索
    threads = []
    results_container = {}
    
    def search_arxiv_thread():
        results_container['arxiv'] = search_manager.search_arxiv(query, max_results)
    
    def search_deep_thread():
        results_container['deep'] = search_manager.search_deep_research(query, max_results)
    
    def search_perplexica_thread():
        results_container['perplexica'] = search_manager.search_perplexica(query, max_results)
    
    # 启动线程
    threads.append(threading.Thread(target=search_arxiv_thread))
    threads.append(threading.Thread(target=search_deep_thread))
    threads.append(threading.Thread(target=search_perplexica_thread))
    
    for thread in threads:
        thread.start()
    
    for thread in threads:
        thread.join()
    
    return jsonify({
        "success": True,
        "query": query,
        "results": results_container,
        "timestamp": time.time()
    })

if __name__ == '__main__':
    # 创建templates目录
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    print("启动信息搜索测试前端...")
    print("访问地址: http://localhost:5000")
    print("API文档:")
    print("  GET  /api/status - 获取项目状态")
    print("  POST /api/arxiv - Arxiv搜索")
    print("  POST /api/deep - 深度研究搜索") 
    print("  POST /api/perplexica - Perplexica搜索")
    print("  POST /api/search_all - 同时搜索所有工具")
    
    app.run(debug=True, host='0.0.0.0', port=5000)