"""
DeepSeek GPT Provider
将OpenAI GPT-3依赖改为DeepSeek
"""
import os
from openai import OpenAI
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class DeepSeekProvider:
    """DeepSeek GPT提供者类"""
    
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY", "sk-db0198a49d524deb855f3ba7232f5217")
        self.api_base = os.getenv("OPENAI_API_BASE", "https://api.deepseek.com/v1")
        self.model = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
        
        # 配置OpenAI客户端以使用DeepSeek
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.api_base
        )
    
    def chat_completion(
        self, 
        messages: List[Dict[str, str]], 
        temperature: float = 0.7,
        max_tokens: int = 2000,
        stream: bool = False
    ) -> Dict[str, Any]:
        """
        调用DeepSeek聊天完成API
        
        Args:
            messages: 消息列表
            temperature: 温度参数
            max_tokens: 最大token数
            stream: 是否流式输出
            
        Returns:
            API响应
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=stream
            )
            return response
        except Exception as e:
            print(f"DeepSeek API调用错误: {e}")
            raise e
    
    def generate_summary(self, text: str, language: str = "zh") -> str:
        """
        生成文本摘要
        
        Args:
            text: 要摘要的文本
            language: 语言代码
            
        Returns:
            生成的摘要
        """
        messages = [
            {
                "role": "system", 
                "content": f"你是一个专业的文本摘要助手。请用{language}语言为以下文本生成简洁明了的摘要："
            },
            {
                "role": "user", 
                "content": text
            }
        ]
        
        response = self.chat_completion(messages)
        return response.choices[0].message.content
    
    def generate_notes(self, video_content: str, language: str = "zh") -> str:
        """
        生成视频笔记
        
        Args:
            video_content: 视频内容文本
            language: 语言代码
            
        Returns:
            生成的笔记
        """
        messages = [
            {
                "role": "system", 
                "content": f"你是一个专业的视频内容分析师。请用{language}语言为以下视频内容生成结构化的学习笔记，包括要点、关键概念和总结："
            },
            {
                "role": "user", 
                "content": video_content
            }
        ]
        
        response = self.chat_completion(messages)
        return response.choices[0].message.content
    
    def translate_text(self, text: str, target_language: str = "zh") -> str:
        """
        翻译文本
        
        Args:
            text: 要翻译的文本
            target_language: 目标语言
            
        Returns:
            翻译后的文本
        """
        messages = [
            {
                "role": "system", 
                "content": f"你是一个专业的翻译助手。请将以下文本翻译成{target_language}语言："
            },
            {
                "role": "user", 
                "content": text
            }
        ]
        
        response = self.chat_completion(messages)
        return response.choices[0].message.content

# 创建全局实例
deepseek_provider = DeepSeekProvider()
