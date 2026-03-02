#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Crawl4AI 中文前端界面
提供简单易用的网页爬虫测试界面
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

# 添加Crawl4AI路径
crawl4ai_path = Path(__file__).parent / "Crawl4AI网页爬虫" / "crawl4ai"
if crawl4ai_path.exists():
    sys.path.insert(0, str(crawl4ai_path))

try:
    from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
    CRAWL4AI_AVAILABLE = True
except ImportError:
    CRAWL4AI_AVAILABLE = False
    print("警告: Crawl4AI 未安装或路径不正确")

app = FastAPI(title="Crawl4AI 爬虫测试界面", version="1.0.0")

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
    max_pages: int = Form(1),
    headless: bool = Form(True),
    wait_for: int = Form(2),
    extract_links: bool = Form(True),
    extract_images: bool = Form(True)
):
    """执行爬虫任务"""
    logger.info(f"开始爬取任务: {url}, 最大页面数: {max_pages}")
    
    if not CRAWL4AI_AVAILABLE:
        logger.error("Crawl4AI 未正确安装")
        raise HTTPException(status_code=500, detail="Crawl4AI 未正确安装")
    
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
        logger.info(f"自动添加https协议: {url}")
    
    try:
        # 配置浏览器
        browser_config = BrowserConfig(
            headless=headless,
            verbose=True,
            extra_args=[
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu"
            ]
        )
        
        # 配置爬虫运行参数 - 使用支持的参数
        from crawl4ai import CacheMode
        run_config = CrawlerRunConfig(
            word_count_threshold=10,
            wait_for=str(wait_for),  # 转换为字符串
            cache_mode=CacheMode.BYPASS,  # 使用正确的缓存模式
            exclude_external_links=not extract_links  # 使用支持的参数控制链接提取
        )
        
        results = []
        
        async with AsyncWebCrawler(config=browser_config) as crawler:
            logger.info("浏览器实例创建成功")
            if max_pages == 1:
                # 单页面爬取
                logger.info(f"开始爬取单页面: {url}")
                result = await crawler.arun(url, config=run_config)
                logger.info(f"单页面爬取完成: {url}")
                
                # 检查结果是否为空
                if result is None:
                    results.append({
                        "url": url,
                        "title": "爬取失败",
                        "markdown": "",
                        "links": [],
                        "images": [],
                        "success": False,
                        "error": "爬取结果为空"
                    })
                else:
                    # 提取图片信息
                    images = []
                    if hasattr(result, 'media') and result.media:
                        if isinstance(result.media, list):
                            images = result.media[:5]  # 限制图片数量
                        elif isinstance(result.media, dict):
                            # 如果是字典，提取值
                            media_values = list(result.media.values())
                            images = media_values[:5]
                    elif hasattr(result, 'images') and result.images:
                        if isinstance(result.images, list):
                            images = result.images[:5]
                        elif isinstance(result.images, dict):
                            image_values = list(result.images.values())
                            images = image_values[:5]
                    
                    # 安全获取元数据
                    metadata = getattr(result, 'metadata', {}) or {}
                    title = metadata.get("title", "无标题") if metadata else "无标题"
                    
                    results.append({
                        "url": url,
                        "title": title,
                        "markdown": getattr(result, 'markdown', '') or '',
                        "links": result.links[:10] if hasattr(result, 'links') and result.links else [],
                        "images": images,
                        "success": True,
                        "error": None
                    })
            else:
                # 多页面爬取
                # 先获取主页面链接
                main_result = await crawler.arun(url, config=run_config)
                if main_result.links:
                    # 获取内部链接
                    internal_links = [link for link in main_result.links 
                                    if link.get("href", "").startswith(('http://', 'https://')) 
                                    and url in link.get("href", "")]
                    
                    # 限制爬取数量
                    crawl_urls = [url] + [link["href"] for link in internal_links[:max_pages-1]]
                    
                    for crawl_url in crawl_urls:
                        try:
                            result = await crawler.arun(crawl_url, config=run_config)
                            
                            # 检查结果是否为空
                            if result is None:
                                results.append({
                                    "url": crawl_url,
                                    "title": "爬取失败",
                                    "markdown": "",
                                    "links": [],
                                    "images": [],
                                    "success": False,
                                    "error": "爬取结果为空"
                                })
                            else:
                                # 提取图片信息
                                images = []
                                if hasattr(result, 'media') and result.media:
                                    if isinstance(result.media, list):
                                        images = result.media[:3]
                                    elif isinstance(result.media, dict):
                                        # 如果是字典，提取值
                                        media_values = list(result.media.values())
                                        images = media_values[:3]
                                elif hasattr(result, 'images') and result.images:
                                    if isinstance(result.images, list):
                                        images = result.images[:3]
                                    elif isinstance(result.images, dict):
                                        image_values = list(result.images.values())
                                        images = image_values[:3]
                                
                                # 安全获取元数据
                                metadata = getattr(result, 'metadata', {}) or {}
                                title = metadata.get("title", "无标题") if metadata else "无标题"
                                markdown = getattr(result, 'markdown', '') or ''
                                
                                results.append({
                                    "url": crawl_url,
                                    "title": title,
                                    "markdown": markdown[:1000] + "..." if len(markdown) > 1000 else markdown,
                                    "links": result.links[:5] if hasattr(result, 'links') and result.links else [],
                                    "images": images,
                                    "success": True,
                                    "error": None
                                })
                        except Exception as e:
                            results.append({
                                "url": crawl_url,
                                "title": "爬取失败",
                                "markdown": "",
                                "links": [],
                                "images": [],
                                "success": False,
                                "error": str(e)
                            })
        
        # 保存结果到文件
        result_file = results_dir / f"crawl_result_{len(results)}_pages.json"
        async with aiofiles.open(result_file, 'w', encoding='utf-8') as f:
            await f.write(json.dumps(results, ensure_ascii=False, indent=2))
        
        return JSONResponse(content={
            "success": True,
            "message": f"成功爬取 {len(results)} 个页面",
            "results": results,
            "result_file": str(result_file)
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
    print("🚀 启动 Crawl4AI 中文测试界面...")
    print("📱 访问地址: http://localhost:8000")
    print("🔧 Crawl4AI 状态:", "✅ 可用" if CRAWL4AI_AVAILABLE else "❌ 不可用")
    
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
