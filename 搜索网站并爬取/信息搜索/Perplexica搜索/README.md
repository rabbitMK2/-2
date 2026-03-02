# Perplexica搜索

基于Perplexica的智能搜索系统

## 功能特性

- 智能搜索算法
- 多模态搜索支持
- 实时结果优化
- 个性化推荐

## 使用方法

```python
from perplexica_search import PerplexicaSearcher

searcher = PerplexicaSearcher()
results = searcher.search("quantum computing", mode="advanced")
```

## 安装依赖

```bash
pip install transformers torch requests
```

## API接口

- `search(query, mode="standard")`: 智能搜索
- `get_suggestions(query)`: 获取搜索建议
- `optimize_results(results)`: 优化搜索结果
