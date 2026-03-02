#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Crawl4AI 全面诊断工具
详细检查所有可能的问题
"""

import sys
import os
import subprocess
import importlib
import traceback
from pathlib import Path

def print_section(title):
    """打印章节标题"""
    print("\n" + "=" * 60)
    print(f"🔍 {title}")
    print("=" * 60)

def print_result(success, message):
    """打印结果"""
    status = "✅" if success else "❌"
    print(f"{status} {message}")

def check_python_environment():
    """检查Python环境"""
    print_section("Python环境检查")
    
    # Python版本
    version = sys.version_info
    print(f"Python版本: {version.major}.{version.minor}.{version.micro}")
    print(f"Python路径: {sys.executable}")
    print(f"Python平台: {sys.platform}")
    
    version_ok = version.major >= 3 and version.minor >= 8
    print_result(version_ok, f"Python版本 {'符合' if version_ok else '不符合'}要求 (需要3.8+)")
    
    # 环境变量
    print(f"\n环境变量:")
    print(f"PATH: {os.environ.get('PATH', '未设置')[:100]}...")
    print(f"PYTHONPATH: {os.environ.get('PYTHONPATH', '未设置')}")
    
    return version_ok

def check_pip_and_packages():
    """检查pip和包管理"""
    print_section("包管理检查")
    
    # 检查pip
    try:
        import pip
        print_result(True, f"pip已安装: {pip.__version__}")
    except ImportError:
        print_result(False, "pip未安装")
        return False
    
    # 检查conda
    try:
        result = subprocess.run(['conda', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print_result(True, f"conda已安装: {result.stdout.strip()}")
        else:
            print_result(False, "conda未安装或不可用")
    except FileNotFoundError:
        print_result(False, "conda未安装")
    
    return True

def check_system_dependencies():
    """检查系统依赖"""
    print_section("系统依赖检查")
    
    # 检查OpenSSL系统库
    try:
        result = subprocess.run(['openssl', 'version'], capture_output=True, text=True)
        if result.returncode == 0:
            print_result(True, f"系统OpenSSL: {result.stdout.strip()}")
        else:
            print_result(False, "系统OpenSSL不可用")
    except FileNotFoundError:
        print_result(False, "系统OpenSSL未安装")
    
    # 检查其他系统工具
    tools = ['git', 'curl', 'wget']
    for tool in tools:
        try:
            result = subprocess.run([tool, '--version'], capture_output=True, text=True)
            if result.returncode == 0:
                print_result(True, f"{tool}已安装")
            else:
                print_result(False, f"{tool}不可用")
        except FileNotFoundError:
            print_result(False, f"{tool}未安装")

def check_python_packages():
    """检查Python包"""
    print_section("Python包检查")
    
    packages = [
        ('OpenSSL', 'OpenSSL.crypto'),
        ('cryptography', 'cryptography'),
        ('crawl4ai', 'crawl4ai'),
        ('playwright', 'playwright'),
        ('fastapi', 'fastapi'),
        ('uvicorn', 'uvicorn'),
        ('jinja2', 'jinja2'),
        ('aiofiles', 'aiofiles'),
        ('requests', 'requests'),
        ('asyncio', 'asyncio'),
        ('pathlib', 'pathlib'),
        ('json', 'json'),
        ('os', 'os'),
        ('sys', 'sys')
    ]
    
    results = {}
    for package, import_name in packages:
        try:
            module = importlib.import_module(import_name)
            version = getattr(module, '__version__', '未知版本')
            print_result(True, f"{package}: {version}")
            results[package] = True
        except ImportError as e:
            print_result(False, f"{package}: 导入失败 - {e}")
            results[package] = False
        except Exception as e:
            print_result(False, f"{package}: 其他错误 - {e}")
            results[package] = False
    
    return results

def check_crawl4ai_installation():
    """检查Crawl4AI安装"""
    print_section("Crawl4AI安装检查")
    
    # 检查Crawl4AI路径
    crawl4ai_path = Path(__file__).parent / "Crawl4AI网页爬虫" / "crawl4ai"
    print(f"Crawl4AI路径: {crawl4ai_path}")
    print(f"路径存在: {crawl4ai_path.exists()}")
    
    if crawl4ai_path.exists():
        # 检查关键文件
        key_files = [
            "__init__.py",
            "async_webcrawler.py", 
            "models.py",
            "ssl_certificate.py"
        ]
        
        for file_name in key_files:
            file_path = crawl4ai_path / file_name
            exists = file_path.exists()
            print_result(exists, f"{file_name}: {'存在' if exists else '不存在'}")
            
            if file_name == "ssl_certificate.py" and exists:
                # 检查ssl_certificate.py的内容
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if 'import OpenSSL.crypto' in content:
                            print_result(False, "ssl_certificate.py 依赖 OpenSSL.crypto")
                        else:
                            print_result(True, "ssl_certificate.py 不依赖 OpenSSL.crypto")
                except Exception as e:
                    print_result(False, f"无法读取 ssl_certificate.py: {e}")
    
    # 尝试导入Crawl4AI
    try:
        # 添加路径
        if crawl4ai_path.exists():
            sys.path.insert(0, str(crawl4ai_path))
        
        from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
        print_result(True, "Crawl4AI导入成功")
        return True
    except ImportError as e:
        print_result(False, f"Crawl4AI导入失败: {e}")
        print(f"详细错误信息:")
        traceback.print_exc()
        return False
    except Exception as e:
        print_result(False, f"Crawl4AI其他错误: {e}")
        print(f"详细错误信息:")
        traceback.print_exc()
        return False

def check_network_connectivity():
    """检查网络连接"""
    print_section("网络连接检查")
    
    test_urls = [
        "https://httpbin.org/html",
        "https://www.baidu.com",
        "https://pypi.org",
        "https://github.com"
    ]
    
    for url in test_urls:
        try:
            import requests
            response = requests.get(url, timeout=10)
            print_result(response.status_code == 200, f"{url}: {response.status_code}")
        except ImportError:
            print_result(False, f"{url}: requests模块未安装")
            break
        except Exception as e:
            print_result(False, f"{url}: 连接失败 - {e}")

def check_file_permissions():
    """检查文件权限"""
    print_section("文件权限检查")
    
    current_dir = Path(__file__).parent
    test_dirs = [
        current_dir,
        current_dir / "templates",
        current_dir / "static",
        current_dir / "results"
    ]
    
    for test_dir in test_dirs:
        try:
            # 检查读取权限
            readable = os.access(test_dir, os.R_OK)
            # 检查写入权限
            writable = os.access(test_dir, os.W_OK)
            # 检查执行权限
            executable = os.access(test_dir, os.X_OK)
            
            print_result(readable, f"{test_dir.name}: 可读")
            print_result(writable, f"{test_dir.name}: 可写")
            print_result(executable, f"{test_dir.name}: 可执行")
        except Exception as e:
            print_result(False, f"{test_dir.name}: 权限检查失败 - {e}")

def suggest_solutions():
    """建议解决方案"""
    print_section("解决方案建议")
    
    print("🔧 基于检查结果的建议:")
    print()
    
    print("1. 安装缺失的依赖:")
    print("   pip install pyOpenSSL>=23.0.0")
    print("   pip install cryptography>=41.0.0")
    print("   pip install crawl4ai>=0.7.4")
    print()
    
    print("2. 如果pip安装失败，尝试conda:")
    print("   conda install pyopenssl cryptography")
    print()
    
    print("3. 如果仍有问题，尝试重新安装Python:")
    print("   - 下载Python 3.8+ from https://www.python.org/downloads/")
    print("   - 确保勾选'Add Python to PATH'")
    print()
    
    print("4. 检查系统依赖:")
    print("   - Windows: 确保安装了Visual C++ Redistributable")
    print("   - 确保有足够的磁盘空间")
    print()
    
    print("5. 使用虚拟环境:")
    print("   python -m venv venv")
    print("   venv\\Scripts\\activate")
    print("   pip install -r requirements.txt")

def main():
    """主诊断函数"""
    print("🔍 Crawl4AI 全面诊断工具")
    print("=" * 60)
    
    # 执行所有检查
    checks = [
        ("Python环境", check_python_environment),
        ("包管理", check_pip_and_packages),
        ("系统依赖", check_system_dependencies),
        ("Python包", check_python_packages),
        ("Crawl4AI安装", check_crawl4ai_installation),
        ("网络连接", check_network_connectivity),
        ("文件权限", check_file_permissions)
    ]
    
    results = {}
    for name, check_func in checks:
        try:
            result = check_func()
            results[name] = result
        except Exception as e:
            print_result(False, f"{name}检查失败: {e}")
            results[name] = False
    
    # 总结
    print_section("诊断总结")
    
    total_checks = len(results)
    passed_checks = sum(1 for result in results.values() if result)
    
    print(f"总检查项: {total_checks}")
    print(f"通过检查: {passed_checks}")
    print(f"失败检查: {total_checks - passed_checks}")
    
    if passed_checks == total_checks:
        print_result(True, "所有检查通过！环境配置正确")
    else:
        print_result(False, f"有 {total_checks - passed_checks} 项检查失败")
    
    # 提供解决方案
    suggest_solutions()
    
    print("\n" + "=" * 60)
    print("诊断完成！请根据上述建议修复问题。")
    print("=" * 60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️ 诊断被用户中断")
    except Exception as e:
        print(f"\n\n❌ 诊断过程中发生错误: {e}")
        traceback.print_exc()
        sys.exit(1)
