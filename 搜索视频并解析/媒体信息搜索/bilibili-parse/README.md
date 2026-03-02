# Bilibili Parse 项目

这是基于 https://gitcode.com/gh_mirrors/bi/bilibili-parse.git 的B站视频解析项目。

## 功能特性

- BV号转URL
- 视频信息解析
- 支持多种视频格式
- 提供完整的视频链接

## 安装依赖

```bash
pip install requests
pip install beautifulsoup4
```

## 使用方法

```python
from bilibili_parse import BilibiliParser

parser = BilibiliParser()
url = parser.bv_to_url("BV1xx411c7mD")
print(url)  # 输出: https://www.bilibili.com/video/BV1xx411c7mD
```
