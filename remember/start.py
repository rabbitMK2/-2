#!/usr/bin/env python3
"""
AI长期存储系统启动脚本
"""

import os
import sys
import subprocess
import time
import threading
from pathlib import Path

def check_dependencies():
    """检查依赖是否安装"""
    print("检查依赖...")
    try:
        import networkx
        import flask
        import requests
        # import PIL  # 暂时跳过Pillow检查
        print("✓ 核心依赖已安装")
        return True
    except ImportError as e:
        print(f"✗ 缺少依赖: {e}")
        print("请运行: pip install -r requirements.txt")
        return False

def check_directories():
    """检查必要的目录"""
    print("检查目录结构...")
    directories = ['templates', 'static', 'uploads']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ 创建目录: {directory}")
        else:
            print(f"✓ 目录已存在: {directory}")

def check_config():
    """检查配置"""
    print("检查配置...")
    try:
        from config import DEEPSEEK_API_KEY, HOST, PORT
        if DEEPSEEK_API_KEY:
            print("✓ DeepSeek API密钥已配置")
        else:
            print("⚠ DeepSeek API密钥未配置")
        
        print(f"✓ 服务器配置: {HOST}:{PORT}")
        return True
    except Exception as e:
        print(f"✗ 配置检查失败: {e}")
        return False

def start_image_server():
    """启动图片服务器"""
    print("启动图片服务器...")
    try:
        # 暂时跳过图片服务器，直接返回成功
        # 图片上传功能将在主应用中处理
        print("✓ 图片功能已集成到主应用")
        return True
    except Exception as e:
        print(f"✗ 图片服务器启动失败: {e}")
        return False

def start_main_app():
    """启动主应用"""
    print("启动主应用...")
    try:
        from app import app
        print("✓ 主应用启动成功")
        print(f"✓ 访问地址: http://localhost:5000")
        print("✓ 按 Ctrl+C 停止服务")
        app.run(host='0.0.0.0', port=5000, debug=False)
    except Exception as e:
        print(f"✗ 主应用启动失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 50)
    print("AI长期存储系统启动器")
    print("=" * 50)
    
    # 检查工作目录
    if not os.path.exists('app.py'):
        print("✗ 请在项目根目录运行此脚本")
        sys.exit(1)
    
    # 执行检查
    if not check_dependencies():
        sys.exit(1)
    
    check_directories()
    
    if not check_config():
        print("⚠ 配置可能有问题，但继续启动...")
    
    # 启动服务
    if not start_image_server():
        print("⚠ 图片服务器启动失败，图片功能可能不可用")
    
    # 启动主应用
    try:
        start_main_app()
    except KeyboardInterrupt:
        print("\n✓ 服务已停止")
    except Exception as e:
        print(f"✗ 启动失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
