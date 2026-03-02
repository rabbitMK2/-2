# BibiGPT - DeepSeek版本

这是一个基于DeepSeek的视频内容分析和笔记生成工具，已从OpenAI GPT-3迁移到DeepSeek。

## 功能特性

- 🎥 视频内容分析
- 📝 智能笔记生成
- 🌍 多语言支持
- 🔄 内容翻译
- 💬 聊天对话

## 环境要求

- Python 3.8+
- pip
- 有效的DeepSeek API密钥

## 快速开始

### 1. 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

### 2. 配置环境变量

项目根目录的`.env`文件已配置好DeepSeek API：

```
OPENAI_API_KEY=sk-db0198a49d524deb855f3ba7232f5217
OPENAI_API_BASE=https://api.deepseek.com/v1
DEEPSEEK_MODEL=deepseek-chat
```

### 3. 启动服务

#### 方法1：使用启动脚本
```bash
# Windows
start.bat

# Linux/Mac
chmod +x start.sh
./start.sh
```

#### 方法2：直接启动
```bash
cd backend
python main.py
```

### 4. 访问应用

服务启动后，访问：
- API文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/health
- 根路径: http://localhost:8000/

## API接口

### 聊天对话
```bash
POST /api/v1/gpt/chat
{
    "messages": [
        {"role": "user", "content": "你好"}
    ],
    "temperature": 0.7,
    "max_tokens": 2000
}
```

### 视频分析
```bash
POST /api/v1/gpt/video-analysis
{
    "video_title": "视频标题",
    "video_description": "视频描述",
    "transcript": "视频转录内容",
    "language": "zh"
}
```

### 生成笔记
```bash
POST /api/v1/gpt/generate-notes
{
    "content": "要分析的内容",
    "content_type": "video",
    "language": "zh"
}
```

### 内容翻译
```bash
POST /api/v1/gpt/translate
{
    "content": "要翻译的内容",
    "target_language": "zh"
}
```

## 配置说明

### 环境变量

| 变量名 | 默认值 | 说明 |
|--------|--------|------|
| OPENAI_API_KEY | sk-db0198a49d524deb855f3ba7232f5217 | DeepSeek API密钥 |
| OPENAI_API_BASE | https://api.deepseek.com/v1 | DeepSeek API基础URL |
| DEEPSEEK_MODEL | deepseek-chat | 使用的模型名称 |
| HOST | 0.0.0.0 | 服务器主机 |
| PORT | 8000 | 服务器端口 |
| DEBUG | True | 调试模式 |

### 模型配置

当前使用DeepSeek的`deepseek-chat`模型，你可以根据需要修改`.env`文件中的`DEEPSEEK_MODEL`参数。

## 故障排除

### 1. API密钥错误
确保`.env`文件中的API密钥正确且有效。

### 2. 依赖安装失败
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. 端口被占用
修改`.env`文件中的`PORT`参数或停止占用端口的进程。

### 4. 网络连接问题
确保网络连接正常，可以访问DeepSeek API。

## 开发说明

### 项目结构
```
BiliNote/
├── backend/
│   ├── app/
│   │   ├── gpt/
│   │   │   ├── provider/
│   │   │   │   └── deepseek_provider.py
│   │   │   └── gpt_service.py
│   │   └── routers/
│   │       ├── video_router.py
│   │       └── gpt_router.py
│   ├── main.py
│   └── requirements.txt
├── .env
├── start.bat
└── README_DeepSeek.md
```

### 添加新功能

1. 在`gpt_service.py`中添加新的服务方法
2. 在相应的路由文件中添加API端点
3. 更新文档

## 许可证

本项目基于原BibiGPT项目修改，使用DeepSeek API替代OpenAI GPT-3。
