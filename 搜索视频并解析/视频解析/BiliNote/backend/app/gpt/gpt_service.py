"""
GPT服务模块
使用DeepSeek替代OpenAI GPT-3
"""
from typing import List, Dict, Any, Optional
from .provider.deepseek_provider import deepseek_provider

class GPTService:
    """GPT服务类"""
    
    def __init__(self):
        self.provider = deepseek_provider
    
    async def generate_video_summary(
        self, 
        video_title: str, 
        video_description: str, 
        transcript: str,
        language: str = "zh"
    ) -> Dict[str, Any]:
        """
        生成视频摘要
        
        Args:
            video_title: 视频标题
            video_description: 视频描述
            transcript: 视频转录文本
            language: 语言代码
            
        Returns:
            包含摘要的字典
        """
        # 组合视频信息
        video_content = f"""
标题: {video_title}
描述: {video_description}
转录内容: {transcript}
        """
        
        # 生成摘要
        summary = self.provider.generate_summary(video_content, language)
        
        # 生成笔记
        notes = self.provider.generate_notes(video_content, language)
        
        return {
            "summary": summary,
            "notes": notes,
            "provider": "DeepSeek",
            "model": self.provider.model
        }
    
    async def generate_notes(
        self, 
        content: str, 
        content_type: str = "video",
        language: str = "zh"
    ) -> Dict[str, Any]:
        """
        生成内容笔记
        
        Args:
            content: 内容文本
            content_type: 内容类型
            language: 语言代码
            
        Returns:
            包含笔记的字典
        """
        notes = self.provider.generate_notes(content, language)
        
        return {
            "notes": notes,
            "content_type": content_type,
            "provider": "DeepSeek",
            "model": self.provider.model
        }
    
    async def translate_content(
        self, 
        content: str, 
        target_language: str = "zh"
    ) -> Dict[str, Any]:
        """
        翻译内容
        
        Args:
            content: 要翻译的内容
            target_language: 目标语言
            
        Returns:
            包含翻译的字典
        """
        translation = self.provider.translate_text(content, target_language)
        
        return {
            "translation": translation,
            "target_language": target_language,
            "provider": "DeepSeek",
            "model": self.provider.model
        }
    
    async def chat_completion(
        self, 
        messages: List[Dict[str, str]], 
        temperature: float = 0.7,
        max_tokens: int = 2000
    ) -> Dict[str, Any]:
        """
        聊天完成
        
        Args:
            messages: 消息列表
            temperature: 温度参数
            max_tokens: 最大token数
            
        Returns:
            API响应
        """
        response = self.provider.chat_completion(
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens
        )
        
        return {
            "content": response.choices[0].message.content,
            "provider": "DeepSeek",
            "model": self.provider.model,
            "usage": response.usage
        }

# 创建全局实例
gpt_service = GPTService()
