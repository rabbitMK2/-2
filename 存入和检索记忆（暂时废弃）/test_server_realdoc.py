#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
真实文档测试服务器
提供 HTTP API 接口，测试基于真实文档的向量搜索
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from 真实文档测试系统 import RealDocumentTestSuite
import logging

app = Flask(__name__)
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/')
def index():
    return jsonify({
        'status': 'success',
        'message': '真实文档向量数据库测试服务器运行中',
        'version': '1.0.0'
    })

@app.route('/run-test', methods=['POST'])
def run_test():
    try:
        data = request.json
        test_type = data.get('test_type')
        
        if not test_type:
            return jsonify({
                'success': False,
                'error': '未指定测试类型'
            }), 400
        
        logger.info(f"执行测试: {test_type}")
        
        suite = RealDocumentTestSuite()
        
        if test_type == 'full_workflow':
            results = suite.run_full_test()
        else:
            results = suite.run_single_test(test_type)
        
        return jsonify({
            'success': True,
            'results': results,
            'summary': suite.get_summary()
        })
        
    except Exception as e:
        logger.error(f"测试执行失败: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy',
        'database': '真实文档向量数据库'
    })

if __name__ == '__main__':
    print("=" * 60)
    print("真实文档向量数据库测试服务器")
    print("=" * 60)
    print("服务器地址: http://localhost:5000")
    print("前端界面: test_frontend.html")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=True)

