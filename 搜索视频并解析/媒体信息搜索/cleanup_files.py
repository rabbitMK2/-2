#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
清理无用文件到垃圾回收站
"""

import os
import shutil

def cleanup_files():
    """清理无用文件"""
    media_dir = r"D:\BaiduNetdiskDownload\奥创\媒体信息搜索"
    trash_dir = r"D:\BaiduNetdiskDownload\奥创\垃圾文件回收站"
    
    # 创建垃圾回收站目录
    if not os.path.exists(trash_dir):
        os.makedirs(trash_dir)
        print(f"✅ 创建垃圾回收站: {trash_dir}")
    
    # 需要清理的文件列表
    files_to_clean = [
        "check_projects.py",
        "find_browser_projects.py", 
        "isolated_test.py",
        "test_isolated.bat",
        "debug_test.py",
        "start_debug.bat",
        "simple_debug.py",
        "test_simple.bat",
        "test_fixed_search.py",
        "debug_display.py",
        "test_display.bat",
        "start_fixed_final.bat",
        "cleanup_and_deploy.py"
    ]
    
    print("🧹 开始清理无用文件...")
    print("=" * 50)
    
    moved_count = 0
    for file in files_to_clean:
        source_path = os.path.join(media_dir, file)
        if os.path.exists(source_path):
            try:
                target_path = os.path.join(trash_dir, file)
                shutil.move(source_path, target_path)
                print(f"✅ 移动文件: {file} -> 垃圾回收站")
                moved_count += 1
            except Exception as e:
                print(f"❌ 移动文件失败 {file}: {e}")
        else:
            print(f"⚠️  文件不存在: {file}")
    
    print(f"\n📊 清理完成: 移动了 {moved_count} 个文件")
    print(f"📁 垃圾回收站位置: {trash_dir}")

if __name__ == "__main__":
    cleanup_files()
