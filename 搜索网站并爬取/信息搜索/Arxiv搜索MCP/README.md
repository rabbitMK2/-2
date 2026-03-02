# Arxiv搜索MCP

基于MCP协议的Arxiv论文搜索工具

## 功能特性

- 搜索Arxiv论文
- 基于MCP协议
- 支持多种搜索条件
- 返回详细的论文信息

## 使用方法

```python
from arxiv_search import ArxivSearcher

searcher = ArxivSearcher()
results = searcher.search("machine learning", max_results=10)
```

## 安装依赖

```bash
pip install arxiv requests
```

## API接口

- `search(query, max_results=10)`: 搜索论文
- `get_paper_details(paper_id)`: 获取论文详情
