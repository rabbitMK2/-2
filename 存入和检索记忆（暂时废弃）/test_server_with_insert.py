#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
支持自定义文章插入的测试服务器
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from 真实文档测试系统 import RealDocumentTestSuite, DocumentVectorDB, ARTICLE_1, ARTICLE_2, ARTICLE_3, ARTICLE_4, ARTICLE_5, ARTICLE_6
import logging

app = Flask(__name__)
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 全局数据库实例
global_db = DocumentVectorDB()

@app.route('/')
def index():
    return jsonify({
        'status': 'success',
        'message': '支持自定义文章插入的向量数据库测试服务器',
        'version': '2.0.0'
    })

@app.route('/insert-article', methods=['POST'])
def insert_article():
    """插入自定义文章"""
    try:
        data = request.json
        title = data.get('title', '')
        content = data.get('content', '')
        similarity_threshold = data.get('similarity_threshold', 0.7)
        
        if not title or not content:
            return jsonify({
                'success': False,
                'error': '标题和内容不能为空'
            }), 400
        
        logger.info(f"插入文章: {title}")
        
        result = global_db.insert_document(title, content, similarity_threshold)
        
        return jsonify({
            'success': True,
            'document_id': result['document_id'],
            'similar_documents': result['similar_documents'],
            'inserted_document': result['inserted'],
            'message': f"找到 {len(result['similar_documents'])} 篇相似文档" if result['similar_documents'] else "未找到相似文档"
        })
        
    except Exception as e:
        logger.error(f"插入失败: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/get-sample-articles', methods=['GET'])
def get_sample_articles():
    """获取示例文章"""
    return jsonify({
        'success': True,
        'articles': [
            {
                'id': 1,
                'title': '人工智能在现代社会中的应用',
                'content': ARTICLE_1.strip()
            },
            {
                'id': 2,
                'title': '人工智能技术的挑战与机遇',
                'content': ARTICLE_2.strip()
            },
            {
                'id': 3,
                'title': '区块链技术的应用与发展前景',
                'content': ARTICLE_3.strip()
            },
            {
                'id': 4,
                'title': '云计算对企业数字化转型的影响',
                'content': ARTICLE_4.strip()
            },
            {
                'id': 5,
                'title': '量子计算技术的突破与挑战',
                'content': ARTICLE_5.strip()
            },
            {
                'id': 6,
                'title': '物联网技术在智慧城市建设中的应用',
                'content': ARTICLE_6.strip()
            }
        ]
    })

@app.route('/get-all-documents', methods=['GET'])
def get_all_documents():
    """获取所有文档"""
    return jsonify({
        'success': True,
        'documents': global_db.documents,
        'count': global_db.count()
    })

@app.route('/clear-database', methods=['POST'])
def clear_database():
    """清空数据库"""
    global global_db
    global_db = DocumentVectorDB()
    return jsonify({
        'success': True,
        'message': '数据库已清空'
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy',
        'database': '真实文档向量数据库',
        'documents_count': global_db.count()
    })

if __name__ == '__main__':
    print("=" * 60)
    print("支持自定义插入的向量数据库测试服务器")
    print("=" * 60)
    print("服务器地址: http://localhost:5000")
    print("前端界面: test_frontend_with_insert.html")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=True)

