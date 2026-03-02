#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
按照官方文档的简化版Crawl4AI界面
严格按照开源项目开发者的使用方式
"""

import asyncio
import json
import os
import sys
import logging
from pathlib import Path
from typing import Optional, Dict, Any
import aiofiles
from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 按照官方文档导入
try:
    from crawl4ai import *
    CRAWL4AI_AVAILABLE = True
    print("✅ Crawl4AI 导入成功")
except ImportError as e:
    CRAWL4AI_AVAILABLE = False
    print(f"❌ Crawl4AI 导入失败: {e}")

app = FastAPI(title="Crawl4AI 简化版测试界面", version="1.0.0")

# 创建静态文件目录
static_dir = Path(__file__).parent / "static"
static_dir.mkdir(exist_ok=True)

# 创建模板目录
templates_dir = Path(__file__).parent / "templates"
templates_dir.mkdir(exist_ok=True)

app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")
templates = Jinja2Templates(directory=str(templates_dir))

# 创建结果保存目录
results_dir = Path(__file__).parent / "results"
results_dir.mkdir(exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """主页面"""
    return templates.TemplateResponse("index.html", {
        "request": request,
        "crawl4ai_available": CRAWL4AI_AVAILABLE
    })

@app.post("/crawl")
async def crawl_website(
    url: str = Form(...),
    max_pages: int = Form(1)
):
    """执行爬虫任务 - 按照官方文档的简单方式"""
    logger.info(f"开始爬取任务: {url}, 最大页面数: {max_pages}")
    
    if not CRAWL4AI_AVAILABLE:
        logger.error("Crawl4AI 未正确安装")
        raise HTTPException(status_code=500, detail="Crawl4AI 未正确安装")
    
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
        logger.info(f"自动添加https协议: {url}")
    
    try:
        results = []
        
        # 按照官方文档使用 - 最简单的方式
        async with AsyncWebCrawler() as crawler:
            logger.info("浏览器实例创建成功")
            
            if max_pages == 1:
                # 单页面爬取 - 按照官方文档
                logger.info(f"开始爬取单页面: {url}")
                result = await crawler.arun(url=url)
                logger.info(f"单页面爬取完成: {url}")
                
                # 处理结果
                if result is None:
                    results.append({
                        "url": url,
                        "title": "爬取失败",
                        "markdown": "",
                        "success": False,
                        "error": "爬取结果为空"
                    })
                else:
                    # 安全获取结果
                    title = "无标题"
                    markdown = ""
                    
                    if hasattr(result, 'metadata') and result.metadata:
                        title = result.metadata.get("title", "无标题")
                    
                    if hasattr(result, 'markdown') and result.markdown:
                        markdown = result.markdown
                    
                    results.append({
                        "url": url,
                        "title": title,
                        "markdown": markdown,
                        "success": True,
                        "error": None
                    })
            else:
                # 多页面爬取 - 简化版
                logger.info(f"开始爬取多页面: {url}, 最大页面数: {max_pages}")
                
                # 先获取主页面
                main_result = await crawler.arun(url=url)
                if main_result and hasattr(main_result, 'links') and main_result.links:
                    # 获取内部链接
                    internal_links = []
                    for link in main_result.links:
                        if isinstance(link, dict) and link.get("href", "").startswith(('http://', 'https://')):
                            if url in link.get("href", ""):
                                internal_links.append(link["href"])
                    
                    # 限制爬取数量
                    crawl_urls = [url] + internal_links[:max_pages-1]
                    
                    for crawl_url in crawl_urls:
                        try:
                            result = await crawler.arun(url=crawl_url)
                            
                            if result is None:
                                results.append({
                                    "url": crawl_url,
                                    "title": "爬取失败",
                                    "markdown": "",
                                    "success": False,
                                    "error": "爬取结果为空"
                                })
                            else:
                                title = "无标题"
                                markdown = ""
                                
                                if hasattr(result, 'metadata') and result.metadata:
                                    title = result.metadata.get("title", "无标题")
                                
                                if hasattr(result, 'markdown') and result.markdown:
                                    markdown = result.markdown[:1000] + "..." if len(result.markdown) > 1000 else result.markdown
                                
                                results.append({
                                    "url": crawl_url,
                                    "title": title,
                                    "markdown": markdown,
                                    "success": True,
                                    "error": None
                                })
                        except Exception as e:
                            results.append({
                                "url": crawl_url,
                                "title": "爬取失败",
                                "markdown": "",
                                "success": False,
                                "error": str(e)
                            })
                else:
                    # 没有找到链接，只爬取主页面
                    if main_result:
                        title = "无标题"
                        markdown = ""
                        
                        if hasattr(main_result, 'metadata') and main_result.metadata:
                            title = main_result.metadata.get("title", "无标题")
                        
                        if hasattr(main_result, 'markdown') and main_result.markdown:
                            markdown = main_result.markdown
                        
                        results.append({
                            "url": url,
                            "title": title,
                            "markdown": markdown,
                            "success": True,
                            "error": None
                        })
        
        # 保存结果到文件
        if results:
            result_file = results_dir / f"crawl_result_{len(results)}_pages.json"
            async with aiofiles.open(result_file, 'w', encoding='utf-8') as f:
                await f.write(json.dumps(results, ensure_ascii=False, indent=2))
        
        return JSONResponse(content={
            "success": True,
            "message": f"成功爬取 {len(results)} 个页面",
            "results": results,
            "result_file": str(result_file) if results else None
        })
        
    except Exception as e:
        logger.error(f"爬取过程中发生错误: {str(e)}", exc_info=True)
        return JSONResponse(content={
            "success": False,
            "message": f"爬取失败: {str(e)}",
            "results": [],
            "error": str(e)
        }, status_code=500)

@app.get("/health")
async def health_check():
    """健康检查"""
    return JSONResponse(content={
        "status": "healthy",
        "crawl4ai_available": CRAWL4AI_AVAILABLE,
        "python_version": sys.version
    })

@app.get("/results")
async def list_results():
    """列出所有爬取结果"""
    result_files = list(results_dir.glob("*.json"))
    results = []
    
    for file_path in result_files:
        try:
            async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
                content = await f.read()
                data = json.loads(content)
                results.append({
                    "file": file_path.name,
                    "pages": len(data),
                    "size": len(content)
                })
        except Exception as e:
            results.append({
                "file": file_path.name,
                "pages": 0,
                "size": 0,
                "error": str(e)
            })
    
    return JSONResponse(content={"results": results})

if __name__ == "__main__":
    print("🚀 启动 Crawl4AI 简化版测试界面...")
    print("📱 访问地址: http://localhost:8000")
    print("🔧 Crawl4AI 状态:", "✅ 可用" if CRAWL4AI_AVAILABLE else "❌ 不可用")
    
    uvicorn.run(
        "app_simple:app",
        host="0.0.0.0",
        port=8000,
        reload=False,  # 关闭热重载避免问题
        log_level="info"
    )
