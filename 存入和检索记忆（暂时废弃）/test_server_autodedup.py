#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动去重测试服务器
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from 自动去重测试系统 import AutoDedupVectorDB, ARTICLES
import logging

app = Flask(__name__)
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 创建全局数据库实例
global_db = AutoDedupVectorDB(threshold=0.7)

@app.route('/')
def index():
    return jsonify({
        'status': 'success',
        'message': '自动去重向量数据库测试服务器运行中',
        'version': '1.0.0',
        'threshold': 0.7
    })

@app.route('/articles/list', methods=['GET'])
def list_articles():
    """获取可用文章列表"""
    articles_list = []
    for key, article in ARTICLES.items():
        articles_list.append({
            'key': key,
            'title': article['title'],
            'preview': article['content'][:100] + '...'
        })
    return jsonify({
        'success': True,
        'articles': articles_list
    })

@app.route('/insert', methods=['POST'])
def insert_article():
    """插入文章并检查相似度"""
    try:
        data = request.json
        article_key = data.get('article_key')
        
        if not article_key or article_key not in ARTICLES:
            return jsonify({
                'success': False,
                'error': '无效的文章键'
            }), 400
        
        article = ARTICLES[article_key]
        result = global_db.add_document_with_check(article['title'], article['content'])
        
        return jsonify({
            'success': True,
            'added': result['added'],
            'similar_count': result['similar_count'],
            'similar_documents': result['similar_documents'],
            'all_documents': global_db.get_all_documents(),
            'message': '文章已检查相似度' if result['added'] else f'发现 {result["similar_count"]} 篇相似文章'
        })
        
    except Exception as e:
        logger.error(f"插入失败: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/documents', methods=['GET'])
def get_documents():
    """获取所有已插入的文档"""
    try:
        docs = global_db.get_all_documents()
        return jsonify({
            'success': True,
            'count': len(docs),
            'documents': docs
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/reset', methods=['POST'])
def reset_database():
    """重置数据库"""
    global global_db
    global_db = AutoDedupVectorDB(threshold=0.7)
    return jsonify({
        'success': True,
        'message': '数据库已重置'
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy'
    })

if __name__ == '__main__':
    print("=" * 60)
    print("自动去重向量数据库测试服务器")
    print("相似度阈值: 0.7")
    print("=" * 60)
    print("服务器地址: http://localhost:5000")
    print("前端界面: test_frontend_autodedup.html")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=True)

