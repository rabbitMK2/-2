# 视频分析工具对比平台 - DeepSeek版本

这是一个基于DeepSeek AI的视频分析工具对比平台，包含两个主要的视频分析工具，都使用DeepSeek API替代了原来的OpenAI GPT-3。

## 🚀 快速开始

### 方法1：一键启动（推荐）
```bash
# 双击运行
start_all.bat
```

### 方法2：分别启动
```bash
# 启动Video Analyzer
cd video-analyzer-original
start.bat

# 启动BiliNote
cd BiliNote-original
start.bat

# 打开对比页面
index.html
```

## 📁 项目结构

```
视频解析/
├── index.html                 # 对比页面
├── start_all.bat             # 一键启动脚本
├── README.md                 # 项目说明
├── video-analyzer-original/  # Video Analyzer项目
│   ├── main.py              # 主程序
│   ├── requirements.txt     # 依赖包
│   ├── .env                 # 环境配置
│   └── start.bat            # 启动脚本
└── BiliNote-original/       # BiliNote项目
    ├── main.py              # 主程序
    ├── requirements.txt     # 依赖包
    ├── .env                 # 环境配置
    └── start.bat            # 启动脚本
```

## 🛠️ 工具介绍

### 1. Video Analyzer (端口: 8001)
- **功能**: 视频文件上传和分析
- **特点**: 
  - 支持多种视频格式
  - 智能内容识别
  - 关键帧提取
  - 详细分析报告
- **访问**: http://localhost:8001

### 2. BiliNote (端口: 8002)
- **功能**: B站视频笔记生成
- **特点**:
  - 支持B站视频链接分析
  - 手动内容输入
  - 智能笔记生成
  - 学习要点提取
- **访问**: http://localhost:8002

## ⚙️ 配置说明

### DeepSeek API配置
两个项目都使用相同的DeepSeek API配置：
- **API密钥**: sk-db0198a49d524deb855f3ba7232f5217
- **API基础URL**: https://api.deepseek.com/v1
- **模型**: deepseek-chat

### 环境变量
每个项目的`.env`文件包含：
```
OPENAI_API_KEY=sk-db0198a49d524deb855f3ba7232f5217
OPENAI_API_BASE=https://api.deepseek.com/v1
DEEPSEEK_MODEL=deepseek-chat
HOST=0.0.0.0
PORT=8001/8002
DEBUG=True
```

## 🔧 故障排除

### 1. pip安装卡住问题
如果遇到pip安装卡在"Preparing metadata (pyproject.toml)"，解决方案：
```bash
# 升级pip
python -m pip install --upgrade pip

# 使用简化依赖安装
pip install -r requirements_simple.txt --no-cache-dir

# 或者逐个安装
pip install fastapi uvicorn python-multipart python-dotenv openai httpx requests pydantic --no-cache-dir
```

### 2. 端口冲突
- Video Analyzer使用端口8001
- BiliNote使用端口8002
- 如果端口被占用，请修改对应项目的`.env`文件中的PORT参数

### 3. API调用失败
- 检查网络连接
- 确认API密钥有效
- 查看控制台错误信息

## 📊 功能对比

| 功能 | Video Analyzer | BiliNote |
|------|----------------|----------|
| 视频文件上传 | ✅ | ❌ |
| 视频链接分析 | ❌ | ✅ |
| 手动内容输入 | ❌ | ✅ |
| 智能分析 | ✅ | ✅ |
| 笔记生成 | ✅ | ✅ |
| 学习要点 | ✅ | ✅ |
| 多语言支持 | ✅ | ✅ |

## 🎯 使用建议

1. **首次使用**: 建议先运行`start_all.bat`启动所有服务
2. **对比测试**: 使用相同的视频内容在两个工具中测试，对比分析结果
3. **功能选择**: 
   - 有视频文件 → 使用Video Analyzer
   - 有B站链接或文本内容 → 使用BiliNote

## 🔄 更新日志

- **v1.0.0**: 初始版本，集成DeepSeek API
- 支持两个视频分析工具
- 提供对比界面
- 一键启动功能

## 📞 技术支持

如果遇到问题，请检查：
1. Python环境是否正确安装
2. 依赖包是否完整安装
3. 网络连接是否正常
4. API密钥是否有效

## 📄 许可证

本项目基于开源项目修改，使用DeepSeek API替代OpenAI GPT-3。
