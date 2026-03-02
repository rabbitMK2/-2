#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
轻量级测试服务器 - 无需 Docker 版本
提供 HTTP API 接口用于前端调用测试
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from 无需Docker测试系统 import LightweightTestSuite
import logging

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 创建测试套件实例
test_suite = LightweightTestSuite()

@app.route('/')
def index():
    """首页"""
    return jsonify({
        'status': 'success',
        'message': '轻量级测试服务器运行中（无需 Docker）',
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
        
        # 重新创建测试套件（每次测试使用新的数据库实例）
        suite = LightweightTestSuite()
        
        # 执行相应的测试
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
    """健康检查"""
    return jsonify({
        'status': 'healthy',
        'database': '轻量级向量数据库（内存）'
    })

if __name__ == '__main__':
    print("=" * 60)
    print("轻量级向量数据库测试服务器")
    print("无需 Docker，使用纯 Python 实现")
    print("=" * 60)
    print("服务器地址: http://localhost:5000")
    print("前端界面: test_frontend.html")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=True)

