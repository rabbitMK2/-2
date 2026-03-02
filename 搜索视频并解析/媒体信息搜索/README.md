# 媒体信息搜索测试平台

这是一个用于测试两个开源搜索项目的Python前端平台：

- **DDGS (Dux Distributed Global Search)**: 分布式全局搜索，支持文本、图片、视频、新闻、书籍搜索
- **Search with AI**: 基于AI的智能搜索，提供更精准的图片和视频搜索结果

## 功能特性

### 🌐 Web界面
- 现代化UI设计，专注于媒体内容展示
- 响应式布局，支持移动端
- 图片和视频结果网格展示
- 实时搜索状态监控

### 🔍 搜索功能
- **DDGS图片搜索**: 基于DuckDuckGo的分布式图片搜索
- **DDGS视频搜索**: 基于DuckDuckGo的分布式视频搜索
- **AI图片搜索**: 基于AI的智能图片搜索
- **AI视频搜索**: 基于AI的智能视频搜索

### 📊 测试功能
- 统一搜索界面
- 结果对比显示
- 图片/视频预览
- AI置信度显示

## 项目结构

```
媒体信息搜索/
├── media_search_frontend.py    # 主应用文件
├── ddgs_search.py             # DDGS搜索模块
├── search_with_ai.py          # AI搜索模块
├── requirements.txt           # Python依赖
├── start_media_search.bat     # 启动脚本
└── README.md                  # 说明文档
```

## 快速开始

### 1. 启动应用
```bash
# Windows用户
start_media_search.bat

# 或直接运行
python media_search_frontend.py
```

### 2. 访问界面
打开浏览器访问: http://localhost:5001

### 3. 使用说明
1. 在搜索框输入关键词（如：nature, tutorial, machine learning）
2. 选择搜索模式（全部/单个工具）
3. 点击搜索按钮
4. 查看图片和视频搜索结果

## API接口

### 搜索接口
```
POST /api/search
```

### 请求格式
```json
{
    "query": "搜索关键词",
    "mode": "搜索模式"
}
```

### 搜索模式
- `all`: 全部搜索（默认）
- `ddgs_images`: DDGS图片搜索
- `ddgs_videos`: DDGS视频搜索
- `ai_images`: AI图片搜索
- `ai_videos`: AI视频搜索

## 技术架构

### 后端技术
- **Flask**: Web框架
- **DDGS**: 分布式搜索库
- **DeepSeek API**: AI搜索支持
- **模块化设计**: 易于扩展

### 前端技术
- **HTML5**: 页面结构
- **CSS3**: 现代化样式
- **JavaScript**: 交互逻辑
- **响应式设计**: 移动端适配

### 搜索模块
- **DDGS搜索**: 分布式全局搜索
- **AI搜索**: 智能搜索算法
- **图片搜索**: 高质量图片结果
- **视频搜索**: 相关视频内容

## 配置说明

### 端口配置
在 `media_search_frontend.py` 中修改：
```python
app.run(debug=True, host='127.0.0.1', port=5001)
```

### API密钥配置
在 `search_with_ai.py` 中配置DeepSeek API密钥：
```python
self.api_key = "sk-db0198a49d524deb855f3ba7232f5217"
```

## 搜索能力对比

| 功能 | DDGS搜索 | AI搜索 |
|------|----------|--------|
| 图片搜索 | ✅ 分布式搜索 | ✅ AI智能分析 |
| 视频搜索 | ✅ 分布式搜索 | ✅ AI智能分析 |
| 文本搜索 | ✅ 支持 | ❌ 不支持 |
| 新闻搜索 | ✅ 支持 | ❌ 不支持 |
| AI增强 | ❌ 不支持 | ✅ 支持 |
| 置信度评分 | ❌ 不支持 | ✅ 支持 |

## 故障排除

### 常见问题

1. **端口被占用**
   - 修改端口号
   - 关闭占用端口的程序

2. **DDGS模块导入失败**
   - 运行 `pip install ddgs`
   - 检查网络连接

3. **AI搜索失败**
   - 检查API密钥配置
   - 验证网络连接

### 日志查看
应用运行时会在控制台显示详细日志，包括：
- 搜索请求处理
- 模块加载状态
- 错误信息

## 扩展开发

### 添加新的搜索工具

1. 创建新的搜索模块
2. 在 `media_search_frontend.py` 中集成
3. 添加对应的API路由
4. 更新前端页面

### 自定义搜索逻辑

修改搜索模块中的搜索方法，集成实际的搜索工具API。

## 许可证

本项目基于MIT许可证开源。

## 贡献

欢迎提交Issue和Pull Request来改进这个测试平台。

---

**注意**: 本项目主要用于测试和演示搜索功能，实际使用时需要根据具体需求进行优化。
