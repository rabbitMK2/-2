#!/usr/bin/env python3
"""
简化的AI长期存储系统启动脚本
"""

import os
import sys

def main():
    """主函数"""
    print("=" * 50)
    print("AI长期存储系统 - 简化启动")
    print("=" * 50)
    
    # 检查工作目录
    if not os.path.exists('app.py'):
        print("✗ 请在项目根目录运行此脚本")
        sys.exit(1)
    
    # 检查依赖
    try:
        import networkx
        import flask
        import requests
        print("✓ 核心依赖已安装")
    except ImportError as e:
        print(f"✗ 缺少依赖: {e}")
        print("请运行: pip install networkx flask flask-cors requests python-dotenv")
        sys.exit(1)
    
    # 检查目录
    directories = ['templates', 'static', 'uploads']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ 创建目录: {directory}")
    
    print("✓ 目录结构检查完成")
    
    # 启动应用
    print("\n启动AI长期存储系统...")
    print("=" * 50)
    print("访问地址: http://127.0.0.1:8080")
    print("按 Ctrl+C 停止服务")
    print("=" * 50)
    
    try:
        from app import app
        app.run(host='127.0.0.1', port=8080, debug=False)
    except KeyboardInterrupt:
        print("\n✓ 服务已停止")
    except Exception as e:
        print(f"✗ 启动失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()





























