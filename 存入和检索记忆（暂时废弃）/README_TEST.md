# Milvus 向量数据库测试系统

这是一个完整的 Milvus 向量数据库测试系统，包含前端界面、后端测试服务器和全面的功能测试套件。

## 📋 目录结构

```
存入和检索记忆/
├── test_frontend.html          # 前端测试界面
├── test_server.py              # Flask 测试服务器
├── milvus_test_suite.py        # 测试套件核心代码
├── requirements.txt            # Python 依赖包
├── docker-compose.yml          # Milvus Docker 配置
├── 启动测试系统.bat            # Windows 快捷启动脚本
└── README_TEST.md             # 本文件
```

## 🚀 快速开始

### 方法 1: 使用快捷启动脚本（推荐）

1. 双击运行 `启动测试系统.bat`
2. 脚本会自动检查环境、安装依赖并启动服务器
3. 在浏览器中打开 `test_frontend.html`

### 方法 2: 手动启动

#### 1. 安装依赖

```bash
pip install -r requirements.txt
```

#### 2. 启动 Milvus（如果没有运行）

使用 Docker Compose 启动 Milvus：

```bash
docker compose up -d
```

或者使用现有的 Milvus 实例（修改 `milvus_test_suite.py` 中的连接配置）

#### 3. 启动测试服务器

```bash
python test_server.py
```

#### 4. 打开前端界面

在浏览器中打开 `test_frontend.html` 文件

## 🧪 测试功能

测试系统提供以下功能：

### 1. 连接测试
- 测试与 Milvus 数据库的连接
- 验证服务器可访问性

### 2. 创建 Collection
- 创建向量集合
- 配置 Schema 和索引参数

### 3. 插入向量
- 插入测试向量数据
- 验证数据插入功能

### 4. 向量搜索
- 执行相似度搜索
- 测试搜索算法和索引

### 5. 查询向量
- 根据 ID 查询向量
- 测试查询功能

### 6. 集合信息
- 获取集合统计信息
- 显示集合配置

### 7. 删除向量
- 删除指定向量数据
- 验证删除功能

### 8. 删除 Collection
- 删除整个集合
- 清理测试数据

### 9. 完整流程
- 执行完整的 CRUD 测试
- 端到端功能验证

## 📊 测试报告

每个测试都会显示：
- ✅ 测试名称
- 📌 预期输出
- 📌 实际输出
- 📌 详细信息
- ❌ 错误信息（如果有）

## ⚙️ 配置

### 修改 Milvus 连接配置

编辑 `milvus_test_suite.py` 文件：

```python
self.milvus_host = "localhost"    # Milvus 服务器地址
self.milvus_port = "19530"        # Milvus 端口
self.collection_name = "test_collection"  # 测试集合名称
self.dim = 128                    # 向量维度
```

### 修改服务器配置

编辑 `test_server.py` 文件：

```python
app.run(host='0.0.0.0', port=5000)  # 修改端口
```

## 🐛 故障排除

### 问题 1: 无法连接到 Milvus

**解决方案:**
1. 检查 Milvus 是否正在运行: `docker ps`
2. 检查防火墙设置
3. 修改连接配置中的主机和端口

### 问题 2: 依赖包安装失败

**解决方案:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 问题 3: 端口被占用

**解决方案:**
修改 `test_server.py` 中的端口号

### 问题 4: 跨域问题

**解决方案:**
确保浏览器允许本地文件访问 API，或者使用本地服务器：

```bash
python -m http.server 8000
# 然后访问 http://localhost:8000/test_frontend.html
```

## 📚 使用示例

1. **单个功能测试**
   - 点击对应的测试卡片
   - 查看测试结果
   - 分析输出数据

2. **完整流程测试**
   - 点击"完整流程"卡片
   - 系统会依次执行所有测试
   - 查看综合测试报告

## 🔧 技术栈

- **前端**: HTML5 + CSS3 + JavaScript
- **后端**: Python 3.8+
- **框架**: Flask
- **数据库**: Milvus 2.x
- **向量库**: PyMilvus

## 📝 注意事项

1. 首次运行会下载 Docker 镜像（约 1GB）
2. 确保有足够的磁盘空间
3. 建议使用 Python 3.8 或更高版本
4. 建议使用 Chrome 或 Edge 浏览器

## 🆘 需要帮助？

如果测试过程中遇到问题：
1. 检查日志输出
2. 查看错误信息
3. 确保 Milvus 服务正常运行
4. 检查网络连接

## 📄 许可证

本测试系统遵循与 Milvus 相同的开源许可证。

---

**快乐测试！** 🎉

