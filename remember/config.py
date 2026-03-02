import os
from dotenv import load_dotenv

load_dotenv()

# DeepSeek API配置
DEEPSEEK_API_KEY = "sk-db0198a49d524deb855f3ba7232f5217"
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"

# 服务器配置
HOST = "127.0.0.1"
PORT = 8080
DEBUG = False

# 文件上传配置
UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

# 存储配置
LONG_TERM_MEMORY_TAG = "长期记忆"
TEMP_STORAGE_EXPIRY_DAYS = 30
TEMP_STORAGE_REFERENCE_THRESHOLD = 5

# 查询配置
MIN_RELEVANCE_THRESHOLD = 0.33  # 三分之一阈值
