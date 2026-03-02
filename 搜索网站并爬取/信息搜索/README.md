# 信息搜索测试平台

这是一个用于测试三个开源搜索项目的Python前端平台：

- **Arxiv搜索MCP**: 基于MCP协议的Arxiv论文搜索工具
- **DeepResearchAgent**: 深度研究代理，提供智能研究助手功能  
- **Perplexica搜索**: 基于Perplexica的智能搜索系统

## 功能特性

- 🎯 **统一搜索界面**: 一个界面测试所有搜索工具
- 🔍 **并行搜索**: 同时使用多个搜索工具进行搜索
- 📊 **实时状态监控**: 监控各个项目的运行状态
- 🎨 **现代化UI**: 响应式设计，支持移动端
- 📈 **结果对比**: 并排显示不同工具的搜索结果

## 快速开始

### 1. 环境要求

- Python 3.7+
- pip

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 启动应用

**Windows用户:**
```bash
start.bat
```

**Linux/Mac用户:**
```bash
python search_frontend.py
```

### 4. 访问应用

打开浏览器访问: http://localhost:5000

## 项目结构

```
信息搜索/
├── search_frontend.py      # 主应用文件
├── requirements.txt        # Python依赖
├── start.bat             # Windows启动脚本
├── README.md             # 说明文档
├── templates/
│   └── index.html        # 前端页面
├── static/               # 静态资源目录
├── Arxiv搜索MCP/         # Arxiv搜索项目 (待复制)
├── DeepResearchAgent/    # 深度研究项目 (待复制)
└── Perplexica搜索/       # Perplexica项目 (待复制)
```

## API接口

### 获取项目状态
```
GET /api/status
```

### 搜索接口
```
POST /api/arxiv          # Arxiv搜索
POST /api/deep           # 深度研究搜索
POST /api/perplexica     # Perplexica搜索
POST /api/search_all     # 同时搜索所有工具
```

### 请求格式
```json
{
    "query": "搜索关键词",
    "max_results": 10
}
```

## 使用说明

1. **启动应用**: 运行 `start.bat` 或 `python search_frontend.py`
2. **检查状态**: 查看各个项目的运行状态
3. **输入搜索**: 在搜索框中输入关键词
4. **选择模式**: 选择搜索模式（全部/单个工具）
5. **查看结果**: 在结果区域查看搜索结果

## 配置说明

在 `search_frontend.py` 中可以配置：

- 项目路径
- 端口号
- 搜索参数
- 日志级别

## 故障排除

### 常见问题

1. **端口被占用**: 修改 `app.run(port=5000)` 中的端口号
2. **依赖安装失败**: 使用 `pip install --upgrade pip` 升级pip
3. **项目未找到**: 确保三个开源项目已正确复制到对应目录

### 日志查看

应用运行时会在控制台显示详细日志，包括：
- 项目状态检查
- 搜索请求处理
- 错误信息

## 开发说明

### 添加新的搜索工具

1. 在 `PROJECTS_CONFIG` 中添加新项目配置
2. 在 `SearchManager` 类中添加对应的搜索方法
3. 添加对应的API路由
4. 更新前端页面

### 自定义搜索逻辑

修改 `SearchManager` 类中的搜索方法，集成实际的搜索工具API。

## 许可证

本项目基于MIT许可证开源。

## 贡献

欢迎提交Issue和Pull Request来改进这个测试平台。
