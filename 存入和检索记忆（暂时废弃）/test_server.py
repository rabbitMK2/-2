#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Milvus 向量数据库测试服务器
提供 HTTP API 接口用于前端调用测试
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from milvus_test_suite import MilvusTestSuite
import logging

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 创建测试套件实例
test_suite = MilvusTestSuite()

@app.route('/')
def index():
    """首页"""
    return jsonify({
        'status': 'success',
        'message': 'Milvus 测试服务器运行中',
        'version': '1.0.0'
    })

@app.route('/run-test', methods=['POST'])
def run_test():
    """执行测试"""
    try:
        data = request.json
        test_type = data.get('test_type')
        
        if not test_type:
            return jsonify({
                'success': False,
                'error': '未指定测试类型'
            }), 400
        
        logger.info(f"执行测试: {test_type}")
        
        # 执行相应的测试
        results = test_suite.run_test(test_type)
        
        return jsonify({
            'success': True,
            'results': results,
            'summary': test_suite.get_summary()
        })
        
    except Exception as e:
        logger.error(f"测试执行失败: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({
        'status': 'healthy',
        'milvus_connected': test_suite.check_connection()
    })

if __name__ == '__main__':
    print("=" * 60)
    print("Milvus 向量数据库测试服务器")
    print("=" * 60)
    print("服务器地址: http://localhost:5000")
    print("前端界面: test_frontend.html")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=True)

