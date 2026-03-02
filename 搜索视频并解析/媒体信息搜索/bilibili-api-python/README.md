# Bilibili API Python 项目

这是基于 https://github.com/Nemo2011/bilibili-api.git 的B站API Python项目。

## 安装依赖

```bash
pip install bilibili-api-python
pip install aiohttp
```

## 使用方法

```python
import asyncio
from bilibili_api import video

async def main():
    v = video.Video(bvid="BV1uv411q7Mv")
    info = await v.get_info()
    print(info)

if __name__ == "__main__":
    asyncio.run(main())
```

## 搜索视频功能

这个项目可以用来搜索B站视频，获取视频信息，点赞，评论等功能。
