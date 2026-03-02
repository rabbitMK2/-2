#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Arxiv搜索MCP - 基于MCP协议的Arxiv论文搜索工具
"""

import arxiv
import json
import time
from typing import List, Dict, Any

class ArxivSearcher:
    """Arxiv论文搜索器"""
    
    def __init__(self):
        self.client = arxiv.Client()
    
    def search(self, query: str, max_results: int = 10) -> Dict[str, Any]:
        """
        搜索Arxiv论文
        
        Args:
            query: 搜索查询
            max_results: 最大结果数量
            
        Returns:
            搜索结果字典
        """
        try:
            # 构建搜索查询
            search = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.Relevance
            )
            
            results = []
            for result in self.client.results(search):
                paper_info = {
                    "title": result.title,
                    "authors": [author.name for author in result.authors],
                    "abstract": result.summary,
                    "url": result.entry_id,
                    "published": result.published.strftime("%Y-%m-%d"),
                    "categories": result.categories,
                    "pdf_url": result.pdf_url
                }
                results.append(paper_info)
            
            return {
                "success": True,
                "results": results,
                "total": len(results),
                "query": query
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "results": [],
                "total": 0
            }
    
    def get_paper_details(self, paper_id: str) -> Dict[str, Any]:
        """
        获取论文详细信息
        
        Args:
            paper_id: 论文ID
            
        Returns:
            论文详细信息
        """
        try:
            search = arxiv.Search(id_list=[paper_id])
            result = next(self.client.results(search))
            
            return {
                "success": True,
                "paper": {
                    "title": result.title,
                    "authors": [author.name for author in result.authors],
                    "abstract": result.summary,
                    "url": result.entry_id,
                    "published": result.published.strftime("%Y-%m-%d"),
                    "categories": result.categories,
                    "pdf_url": result.pdf_url
                }
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

# 示例使用
if __name__ == "__main__":
    searcher = ArxivSearcher()
    results = searcher.search("machine learning", max_results=5)
    print(json.dumps(results, indent=2, ensure_ascii=False))
