import requests
import json
import base64
from typing import List, Dict, Any, Optional
from config import DEEPSEEK_API_KEY, DEEPSEEK_API_URL
import logging

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AIProcessor:
    def __init__(self):
        self.api_key = DEEPSEEK_API_KEY
        self.api_url = DEEPSEEK_API_URL
        self.session_history = []
    
    def process_conversation(self, user_input: str, image_paths: List[str] = None) -> Dict[str, Any]:
        """处理用户输入，生成AI回复并提取信息"""
        try:
            # 构建消息
            messages = self._build_messages(user_input, image_paths)
            
            # 调用DeepSeek API
            response = self._call_deepseek_api(messages)
            
            if response:
                # 提取AI回复
                ai_reply = response.get('choices', [{}])[0].get('message', {}).get('content', '')
                
                # 使用AI总结对话并提取关键词
                summary_data = self._summarize_and_extract_keywords(user_input, ai_reply, image_paths)
                
                # 更新会话历史
                self.session_history.append({
                    'user_input': user_input,
                    'ai_reply': ai_reply,
                    'timestamp': self._get_current_timestamp()
                })
                
                return {
                    'ai_reply': ai_reply,
                    'summary': summary_data['summary'],
                    'keywords': summary_data['keywords'],
                    'image_urls': summary_data['image_urls'],
                    'is_long_term': summary_data['is_long_term'],
                    'success': True
                }
            else:
                return {'success': False, 'error': 'API调用失败'}
                
        except Exception as e:
            logger.error(f"处理对话时出错: {e}")
            return {'success': False, 'error': str(e)}
    
    def _build_messages(self, user_input: str, image_paths: List[str] = None) -> List[Dict[str, Any]]:
        """构建发送给DeepSeek的消息"""
        messages = [
            {
                "role": "system",
                "content": """你是一个辅助AI，负责处理用户与大模型的交互。请根据以下步骤处理信息：
1. 将接收到的会话内容进行浓缩总结，并提取关键词。
2. 如果会话中包含图片，通过自建服务器将本地图片转换为URL，并将其作为图片标签存储。
3. 根据用户的指示，决定信息是否需要长期存储。
4. 如果需要长期存储，直接存入长期存储层；否则，存入临时存储层，并记录写入日期和引用次数。

请以自然的方式与用户对话，并在回复中自然地包含总结和关键词提取。"""
            }
        ]
        
        # 添加历史对话
        for msg in self.session_history[-5:]:  # 只保留最近5条
            messages.append({"role": "user", "content": msg['user_input']})
            messages.append({"role": "assistant", "content": msg['ai_reply']})
        
        # 添加当前用户输入
        current_message = {"role": "user", "content": user_input}
        
        # 如果有图片，添加图片信息
        if image_paths:
            current_message["content"] += f"\n\n[包含 {len(image_paths)} 张图片]"
        
        messages.append(current_message)
        
        return messages
    
    def _call_deepseek_api(self, messages: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
        """调用DeepSeek API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": "deepseek-chat",
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 2000
        }
        
        try:
            response = requests.post(self.api_url, headers=headers, json=data, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"DeepSeek API调用失败: {e}")
            return None
    
    def _summarize_and_extract_keywords(self, user_input: str, ai_reply: str, 
                                      image_paths: List[str] = None) -> Dict[str, Any]:
        """总结对话并提取关键词"""
        # 构建总结提示词
        summary_prompt = f"""
请对以下对话进行总结并提取关键词：

用户输入：{user_input}
AI回复：{ai_reply}

请按以下格式回复：
总结：[对话的浓缩总结]
关键词：[用逗号分隔的关键词列表]
是否需要长期记忆：[是/否]
图片标签：[如果有图片，列出图片URL，用逗号分隔]
"""
        
        # 调用API进行总结
        summary_messages = [
            {"role": "system", "content": "你是一个专业的对话总结和关键词提取助手。"},
            {"role": "user", "content": summary_prompt}
        ]
        
        try:
            response = self._call_deepseek_api(summary_messages)
            if response:
                content = response.get('choices', [{}])[0].get('message', {}).get('content', '')
                return self._parse_summary_response(content, image_paths)
        except Exception as e:
            logger.error(f"总结处理失败: {e}")
        
        # 如果API调用失败，使用简单处理
        return self._simple_summary(user_input, ai_reply, image_paths)
    
    def _parse_summary_response(self, content: str, image_paths: List[str] = None) -> Dict[str, Any]:
        """解析总结响应"""
        lines = content.split('\n')
        summary = ""
        keywords = []
        is_long_term = False
        image_urls = []
        
        for line in lines:
            line = line.strip()
            if line.startswith('总结：'):
                summary = line[3:].strip()
            elif line.startswith('关键词：'):
                keywords = [k.strip() for k in line[4:].split(',') if k.strip()]
            elif line.startswith('是否需要长期记忆：'):
                is_long_term = '是' in line
            elif line.startswith('图片标签：'):
                image_urls = [url.strip() for url in line[5:].split(',') if url.strip()]
        
        # 如果没有图片URL但有图片路径，生成URL
        if image_paths and not image_urls:
            image_urls = [f"/uploads/{path.split('/')[-1]}" for path in image_paths]
        
        return {
            'summary': summary or content[:200] + "..." if len(content) > 200 else content,
            'keywords': keywords or ['对话', '交流'],
            'is_long_term': is_long_term,
            'image_urls': image_urls
        }
    
    def _simple_summary(self, user_input: str, ai_reply: str, image_paths: List[str] = None) -> Dict[str, Any]:
        """简单的总结处理（备用方案）"""
        # 简单的关键词提取
        keywords = ['对话', '交流']
        
        # 检查是否包含长期记忆关键词
        long_term_keywords = ['记住', '重要', '长期', '永久', '保存']
        is_long_term = any(keyword in user_input for keyword in long_term_keywords)
        
        # 生成图片URL
        image_urls = []
        if image_paths:
            image_urls = [f"/uploads/{path.split('/')[-1]}" for path in image_paths]
        
        # 简单总结
        summary = f"用户询问：{user_input[:100]}... AI回复：{ai_reply[:100]}..."
        
        return {
            'summary': summary,
            'keywords': keywords,
            'is_long_term': is_long_term,
            'image_urls': image_urls
        }
    
    def start_new_session(self) -> Dict[str, Any]:
        """开始新会话，总结当前会话"""
        if not self.session_history:
            return {'summary': '', 'keywords': [], 'message': '没有会话历史'}
        
        # 总结整个会话
        session_text = ""
        for msg in self.session_history:
            session_text += f"用户：{msg['user_input']}\nAI：{msg['ai_reply']}\n\n"
        
        summary_prompt = f"""
请总结以下完整会话并提取关键词：

{session_text}

请按以下格式回复：
总结：[整个会话的浓缩总结]
关键词：[用逗号分隔的关键词列表]
"""
        
        summary_messages = [
            {"role": "system", "content": "你是一个专业的会话总结助手。"},
            {"role": "user", "content": summary_prompt}
        ]
        
        try:
            response = self._call_deepseek_api(summary_messages)
            if response:
                content = response.get('choices', [{}])[0].get('message', {}).get('content', '')
                lines = content.split('\n')
                summary = ""
                keywords = []
                
                for line in lines:
                    line = line.strip()
                    if line.startswith('总结：'):
                        summary = line[3:].strip()
                    elif line.startswith('关键词：'):
                        keywords = [k.strip() for k in line[4:].split(',') if k.strip()]
                
                # 清空会话历史
                self.session_history = []
                
                return {
                    'summary': summary or "会话总结",
                    'keywords': keywords or ['会话', '总结'],
                    'success': True
                }
        except Exception as e:
            logger.error(f"会话总结失败: {e}")
        
        # 备用方案
        self.session_history = []
        return {
            'summary': f"会话包含 {len(self.session_history)} 条对话",
            'keywords': ['会话', '总结'],
            'success': True
        }
    
    def _get_current_timestamp(self) -> str:
        """获取当前时间戳"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_session_history(self) -> List[Dict[str, Any]]:
        """获取会话历史"""
        return self.session_history.copy()





























