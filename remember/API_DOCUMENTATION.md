# AI长期存储系统 - 外部模块调用接口文档

本文档详细说明如何通过HTTP API调用记忆存储系统的所有功能。

## 基础信息

- **服务器地址**: `http://127.0.0.1:5002`
- **协议**: HTTP/HTTPS
- **数据格式**: JSON
- **字符编码**: UTF-8

## 目录

1. [系统管理](#系统管理)
2. [记忆管理](#记忆管理)
3. [搜索功能](#搜索功能)
4. [会话管理](#会话管理)
5. [媒体上传](#媒体上传)
6. [清理与维护](#清理与维护)

---

## 系统管理

### 健康检查

检查服务器状态。

- **URL**: `GET /health`
- **方法**: GET
- **参数**: 无
- **响应**:
  ```json
  {
    "status": "ok",
    "data_dir": "/path/to/data",
    "preferred_dir": "/path/to/preferred",
    "fallback_dir": "/path/to/fallback"
  }
  ```

**示例**:
```bash
curl http://127.0.0.1:5002/health
```

---

### 获取系统统计

获取记忆统计信息。

- **URL**: `GET /stats`
- **方法**: GET
- **参数**: 无
- **响应**:
  ```json
  {
    "longTermCount": 10,
    "tempCount": 5,
    "totalKeywords": 50
  }
  ```

**示例**:
```bash
curl http://127.0.0.1:5002/stats
```

---

## 记忆管理

### 添加记忆

向系统添加新的记忆（长期或临时）。

- **URL**: `POST /memory`
- **方法**: POST
- **请求体**:
  ```json
  {
    "content": "记忆内容",
    "keywords": ["关键词1", "关键词2"],
    "imageUrls": ["http://example.com/image.jpg"],
    "isLongTerm": false,
    "sessionId": "session_123",
    "createdAt": "2024-01-01T00:00:00"  // 可选
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "id": 1704067200000,
    "memory": {
      "id": 1704067200000,
      "content": "记忆内容",
      "keywords": ["关键词1", "关键词2"],
      "imageUrls": ["http://example.com/image.jpg"],
      "isLongTerm": false,
      "sessionId": "session_123",
      "createdAt": "2024-01-01T00:00:00",
      "referenceCount": 0,
      "lastReferenced": "2024-01-01T00:00:00"
    }
  }
  ```

**示例**:
```bash
curl -X POST http://127.0.0.1:5002/memory \
  -H "Content-Type: application/json" \
  -d '{
    "content": "学习了Python编程",
    "keywords": ["Python", "编程", "学习"],
    "isLongTerm": false
  }'
```

---

### 引用记忆

引用记忆将增加其引用计数。当临时记忆的引用次数达到5次时，自动升级为长期记忆。

- **URL**: `POST /memory/reference`
- **方法**: POST
- **请求体**:
  ```json
  {
    "id": 1704067200000
  }
  ```
- **响应**:
  ```json
  {
    "success": true,
    "movedToLongTerm": false,
    "memory": {
      "id": 1704067200000,
      "content": "记忆内容",
      "keywords": ["关键词1"],
      "isLongTerm": false,
      "referenceCount": 1,
      "lastReferenced": "2024-01-01T00:00:00"
    }
  }
  ```

**重要**: `movedToLongTerm` 字段表示该记忆是否因引用次数达到阈值而升级为长期记忆。

**示例**:
```bash
curl -X POST http://127.0.0.1:5002/memory/reference \
  -H "Content-Type: application/json" \
  -d '{"id": 1704067200000}'
```

---

### 删除记忆

删除指定的记忆。

- **URL**: `POST /memory/delete`
- **方法**: POST
- **请求体**:
  ```json
  {
    "id": 1704067200000
  }
  ```
- **响应**:
  ```json
  {
    "success": true
  }
  ```

**示例**:
```bash
curl -X POST http://127.0.0.1:5002/memory/delete \
  -H "Content-Type: application/json" \
  -d '{"id": 1704067200000}'
```

---

### 获取所有记忆

获取所有长期和临时记忆。

- **URL**: `GET /memories`
- **方法**: GET
- **参数**: 无
- **响应**:
  ```json
  {
    "longTerm": [
      {
        "id": 1704067200000,
        "content": "长期记忆内容",
        "keywords": ["关键词1"],
        "imageUrls": [],
        "isLongTerm": true,
        "referenceCount": 0,
        "createdAt": "2024-01-01T00:00:00"
      }
    ],
    "temp": [
      {
        "id": 1704067200001,
        "content": "临时记忆内容",
        "keywords": ["关键词2"],
        "imageUrls": [],
        "isLongTerm": false,
        "referenceCount": 0,
        "createdAt": "2024-01-01T00:00:00"
      }
    ]
  }
  ```

**示例**:
```bash
curl http://127.0.0.1:5002/memories
```

---

## 搜索功能

### 关键词搜索

通过关键词搜索相关记忆。

- **URL**: `POST /search`
- **方法**: POST
- **请求体**:
  ```json
  {
    "keywords": ["Python", "编程"]
  }
  ```
- **响应**:
  ```json
  [
    {
      "id": 1704067200000,
      "content": "学习了Python编程",
      "keywords": ["Python", "编程", "学习"],
      "isLongTerm": false,
      "referenceCount": 0,
      "relevanceScore": 2,
      "commonKeywords": ["Python", "编程"]
    }
  ]
  ```

**说明**: 
- `relevanceScore`: 相关性分数，表示匹配的关键词数量
- `commonKeywords`: 匹配的共同关键词列表

**示例**:
```bash
curl -X POST http://127.0.0.1:5002/search \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["Python", "编程"]}'
```

---

### 按ID搜索

根据记忆ID列表获取记忆。

- **URL**: `POST /search_by_ids`
- **方法**: POST
- **请求体**:
  ```json
  {
    "ids": [1704067200000, 1704067200001]
  }
  ```
  或
  
  ```json
  {
    "ids": "1704067200000, 1704067200001"
  }
  ```

  支持中文逗号分隔：
  
  ```json
  {
    "ids": "1704067200000，1704067200001"
  }
  ```
- **响应**:
  ```json
  [
    {
      "id": 1704067200000,
      "content": "记忆内容",
      "keywords": ["关键词1"],
      "isLongTerm": false,
      "referenceCount": 0,
      "createdAt": "2024-01-01T00:00:00"
    }
  ]
  ```

**示例**:
```bash
curl -X POST http://127.0.0.1:5002/search_by_ids \
  -H "Content-Type: application/json" \
  -d '{"ids": [1704067200000, 1704067200001]}'
```

---

## 会话管理

### 获取所有会话

获取所有保存的会话。

- **URL**: `GET /sessions`
- **方法**: GET
- **参数**: 无
- **响应**:
  ```json
  [
    {
      "id": "session_123",
      "title": "会话标题",
      "messages": [],
      "createdAt": "2024-01-01T00:00:00"
    }
  ]
  ```

---

### 保存会话

保存新的会话。

- **URL**: `POST /sessions`
- **方法**: POST
- **请求体**:
  ```json
  {
    "id": "session_123",
    "title": "会话标题",
    "messages": [],
    "createdAt": "2024-01-01T00:00:00"
  }
  ```
- **响应**:
  ```json
  {
    "success": true
  }
  ```

---

### 删除会话

删除指定的会话。

- **URL**: `POST /sessions/delete`
- **方法**: POST
- **请求体**:
  ```json
  {
    "id": "session_123"
  }
  ```
- **响应**:
  ```json
  {
    "success": true
  }
  ```

---

### 清空所有会话

清空所有会话记录。

- **URL**: `POST /sessions/clear`
- **方法**: POST
- **参数**: 无
- **响应**:
  ```json
  {
    "success": true
  }
  ```

---

## 媒体上传

### 上传媒体文件

上传图片或视频文件。

- **URL**: `POST /media/upload`
- **方法**: POST
- **参数**: FormData
  - `file`: 媒体文件
- **响应**:
  ```json
  {
    "success": true,
    "path": "/data/media/media_1704067200000.jpg"
  }
  ```

**示例**:
```bash
curl -X POST http://127.0.0.1:5002/media/upload \
  -F "file=@/path/to/image.jpg"
```

---

## 清理与维护

### 清理临时存储

清理过期的临时记忆。

- **URL**: `POST /cleanup`
- **方法**: POST
- **请求体**（按时间间隔清理）:
  ```json
  {
    "ms_interval": 2592000000
  }
  ```
  其中 `ms_interval` 的时间单位（毫秒）：
  - 一个月: `2592000000`
  - 24小时: `86400000`
  - 5秒（测试）: `5000`

- **请求体**（按ID清理）:
  ```json
  {
    "ids": [1704067200000, 1704067200001]
  }
  ```

- **请求体**（强制清理所有临时记忆）:
  ```json
  {
    "force_all": true
  }
  ```

- **响应**:
  ```json
  {
    "success": true,
    "removed": 5
  }
  ```

**说明**: 
- 按时间清理：删除创建时间早于当前时间减去指定间隔的临时记忆
- 按ID清理：删除指定的记忆ID
- 强制清理：删除所有临时记忆

**示例**:
```bash
# 删除一个月前的临时记忆
curl -X POST http://127.0.0.1:5002/cleanup \
  -H "Content-Type: application/json" \
  -d '{"ms_interval": 2592000000}'

# 强制清理所有临时记忆
curl -X POST http://127.0.0.1:5002/cleanup \
  -H "Content-Type: application/json" \
  -d '{"force_all": true}'
```

---

### 清空所有数据

清空所有记忆和会话。

- **URL**: `POST /clear_all`
- **方法**: POST
- **参数**: 无
- **响应**:
  ```json
  {
    "success": true
  }
  ```

**⚠️ 警告**: 此操作不可恢复！

**示例**:
```bash
curl -X POST http://127.0.0.1:5002/clear_all
```

---

### 导出记忆

导出记忆为文本格式。

- **URL**: `GET /export?ids=1704067200000,1704067200001`
- **方法**: GET
- **参数**:
  - `ids`: 逗号分隔的记忆ID列表（可选）
- **响应**: 纯文本

**示例**:
```bash
curl http://127.0.0.1:5002/export?ids=1704067200000,1704067200001
```

---

## 集成示例

### Python示例

```python
import requests

BASE_URL = "http://127.0.0.1:5002"

# 添加记忆
def add_memory(content, keywords, is_long_term=False):
    payload = {
        "content": content,
        "keywords": keywords,
        "isLongTerm": is_long_term
    }
    response = requests.post(f"{BASE_URL}/memory", json=payload)
    return response.json()

# 搜索记忆
def search_memories(keywords):
    payload = {"keywords": keywords}
    response = requests.post(f"{BASE_URL}/search", json=payload)
    return response.json()

# 引用记忆
def reference_memory(memory_id):
    payload = {"id": memory_id}
    response = requests.post(f"{BASE_URL}/memory/reference", json=payload)
    return response.json()

# 获取统计信息
def get_stats():
    response = requests.get(f"{BASE_URL}/stats")
    return response.json()

# 自动清理（使用默认的一个月）
def auto_cleanup():
    payload = {"ms_interval": 2592000000}  # 一个月
    response = requests.post(f"{BASE_URL}/cleanup", json=payload)
    return response.json()

# 使用示例
if __name__ == "__main__":
    # 添加记忆
    result = add_memory(
        "学习了Python Flask框架",
        ["Python", "Flask", "学习"],
        is_long_term=False
    )
    print(f"添加成功，ID: {result['id']}")
    
    # 搜索记忆
    results = search_memories(["Python"])
    print(f"找到 {len(results)} 条相关记忆")
    
    # 引用记忆
    ref_result = reference_memory(result['id'])
    if ref_result.get('movedToLongTerm'):
        print("记忆已升级为长期记忆！")
    
    # 获取统计
    stats = get_stats()
    print(f"长期记忆: {stats['longTermCount']}, 临时记忆: {stats['tempCount']}")
```

---

### JavaScript示例

```javascript
const BASE_URL = 'http://127.0.0.1:5002';

// 添加记忆
async function addMemory(content, keywords, isLongTerm = false) {
  const response = await fetch(`${BASE_URL}/memory`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      content,
      keywords,
      isLongTerm
    })
  });
  return await response.json();
}

// 搜索记忆
async function searchMemories(keywords) {
  const response = await fetch(`${BASE_URL}/search`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ keywords })
  });
  return await response.json();
}

// 引用记忆
async function referenceMemory(memoryId) {
  const response = await fetch(`${BASE_URL}/memory/reference`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ id: memoryId })
  });
  return await response.json();
}

// 获取统计信息
async function getStats() {
  const response = await fetch(`${BASE_URL}/stats`);
  return await response.json();
}

// 自动清理
async function autoCleanup() {
  const response = await fetch(`${BASE_URL}/cleanup`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ ms_interval: 2592000000 })  // 一个月
  });
  return await response.json();
}

// 使用示例
(async () => {
  // 添加记忆
  const result = await addMemory(
    '学习了Python Flask框架',
    ['Python', 'Flask', '学习'],
    false
  );
  console.log('添加成功，ID:', result.id);
  
  // 搜索记忆
  const results = await searchMemories(['Python']);
  console.log('找到', results.length, '条相关记忆');
  
  // 引用记忆
  const refResult = await referenceMemory(result.id);
  if (refResult.movedToLongTerm) {
    console.log('记忆已升级为长期记忆！');
  }
  
  // 获取统计
  const stats = await getStats();
  console.log(`长期记忆: ${stats.longTermCount}, 临时记忆: ${stats.tempCount}`);
})();
```

---

## 数据格式说明

### 记忆对象结构

```json
{
  "id": 1704067200000,
  "content": "记忆内容文本",
  "keywords": ["关键词1", "关键词2"],
  "imageUrls": ["http://example.com/image.jpg"],
  "isLongTerm": false,
  "sessionId": "session_123",
  "createdAt": "2024-01-01T00:00:00",
  "referenceCount": 0,
  "lastReferenced": "2024-01-01T00:00:00",
  "movedAt": "2024-01-01T00:00:00"  // 仅在升级为长期记忆时存在
}
```

### 字段说明

| 字段 | 类型 | 说明 |
|------|------|------|
| id | integer | 记忆的唯一标识符（时间戳毫秒） |
| content | string | 记忆的文本内容 |
| keywords | array | 关键词列表 |
| imageUrls | array | 关联的图片URL列表 |
| isLongTerm | boolean | 是否为长期记忆 |
| sessionId | string | 关联的会话ID |
| createdAt | string | 创建时间（ISO 8601格式） |
| referenceCount | integer | 引用次数 |
| lastReferenced | string | 最后引用时间 |
| movedAt | string | 升级为长期记忆的时间（如适用） |

---

## 错误处理

所有接口在错误时返回以下格式：

```json
{
  "success": false,
  "error": "错误描述"
}
```

常见HTTP状态码：
- `200`: 成功
- `400`: 请求参数错误
- `404`: 资源不存在
- `500`: 服务器内部错误

---

## 注意事项

1. **自动升级机制**: 当临时记忆的引用次数达到5次时，系统会自动将其升级为长期记忆。

2. **时间格式**: 所有时间字段使用ISO 8601格式，例如 `2024-01-01T00:00:00`。

3. **数据持久化**: 所有数据自动保存到本地JSON文件，无需手动调用保存接口。

4. **目录同步**: 记忆的ID和关键词会自动同步到 `目录.txt` 文件中。

5. **并发安全**: 系统使用文件锁确保并发访问的安全性。

6. **自动清理**: 系统支持在启动时自动执行清理，详见前端配置。

---

## 更新日志

### 2024年版本

- ✅ 添加localStorage持久化存储清理间隔选择
- ✅ 添加启动时自动清理功能
- ✅ 完善API文档

---

## 技术支持

如有问题或建议，请：
- 查看服务器日志
- 检查网络连接
- 验证服务器地址和端口

---

**版本**: 1.0  
**更新日期**: 2024年  
**作者**: AI长期存储系统开发团队
