#!/usr/bin/env python3
"""
AI长期存储系统 - 交互式服务器
支持真实AI对话和记忆管理
"""

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests
import json
import uuid
from datetime import datetime
import logging
from graph_storage import GraphStorage
from config import DEEPSEEK_API_KEY, DEEPSEEK_API_URL

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 创建Flask应用
app = Flask(__name__)
CORS(app)

# 初始化存储
storage = GraphStorage()

@app.route('/')
def index():
    """主页面"""
    return render_template('interactive_demo.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """处理聊天请求"""
    try:
        data = request.get_json()
        message = data.get('message', '')
        session_history = data.get('session_history', [])
        
        if not message:
            return jsonify({'error': '消息不能为空'}), 400
        
        # 构建消息
        messages = [
            {
                "role": "system",
                "content": "你是一个智能助手，负责与用户对话并帮助管理记忆。请自然、友好地回应用户，并提供有用的信息和建议。"
            }
        ]
        
        # 添加会话历史
        for msg in session_history[-10:]:  # 保留最近10条
            messages.append({
                "role": msg['role'],
                "content": msg['content']
            })
        
        # 添加当前消息
        messages.append({
            "role": "user",
            "content": message
        })
        
        # 调用DeepSeek API
        response = call_deepseek_api(messages)
        
        if response['success']:
            return jsonify({
                'success': True,
                'ai_reply': response['ai_reply']
            })
        else:
            return jsonify({'error': response['error']}), 500
            
    except Exception as e:
        logger.error(f"聊天处理错误: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/summarize', methods=['POST'])
def summarize():
    """总结会话"""
    try:
        data = request.get_json()
        session_history = data.get('session_history', [])
        
        if not session_history:
            return jsonify({'error': '没有会话内容'}), 400
        
        # 构建会话文本
        session_text = ""
        for msg in session_history:
            role = "用户" if msg['role'] == 'user' else "AI"
            session_text += f"{role}: {msg['content']}\n\n"
        
        # 构建总结提示词
        prompt = f"""请对以下对话进行总结并提取关键词：

{session_text}

请按以下格式回复：
总结：[对话的详细总结，包括主要话题和重要信息]
关键词：[用逗号分隔的关键词列表，至少5个关键词]
是否需要长期记忆：[是/否，请根据内容的重要性判断]

注意：如果对话包含学习内容、重要事件、技术知识、个人重要信息等，应该标记为"是"；如果是日常闲聊、临时信息等，应该标记为"否"。"""

        messages = [
            {
                "role": "system",
                "content": "你是一个专业的对话总结助手，擅长提取关键信息和判断内容重要性。"
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
        
        # 调用DeepSeek API
        response = call_deepseek_api(messages, temperature=0.3)
        
        if response['success']:
            # 解析回复
            content = response['ai_reply']
            summary_data = parse_summary_response(content)
            
            # 存储记忆
            memory_id = storage.add_memory(
                content=summary_data['summary'],
                keywords=summary_data['keywords'],
                is_long_term=summary_data['is_long_term']
            )
            
            return jsonify({
                'success': True,
                'summary': summary_data['summary'],
                'keywords': summary_data['keywords'],
                'is_long_term': summary_data['is_long_term'],
                'memory_id': memory_id
            })
        else:
            return jsonify({'error': response['error']}), 500
            
    except Exception as e:
        logger.error(f"总结处理错误: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/search', methods=['POST'])
def search():
    """搜索记忆"""
    try:
        data = request.get_json()
        query = data.get('query', '')
        
        if not query:
            return jsonify({'error': '查询不能为空'}), 400
        
        # 将查询转换为关键词列表
        keywords = [k.strip() for k in query.split(',') if k.strip()]
        
        # 搜索记忆
        results = storage.search_memories(keywords)
        
        return jsonify({
            'success': True,
            'results': results,
            'count': len(results)
        })
        
    except Exception as e:
        logger.error(f"搜索错误: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def stats():
    """获取统计信息"""
    try:
        stats = storage.get_memory_stats()
        return jsonify({
            'success': True,
            'stats': stats
        })
    except Exception as e:
        logger.error(f"获取统计信息错误: {e}")
        return jsonify({'error': str(e)}), 500

def call_deepseek_api(messages, temperature=0.7, max_tokens=2000):
    """调用DeepSeek API"""
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "deepseek-chat",
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens
    }
    
    try:
        response = requests.post(DEEPSEEK_API_URL, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        ai_reply = result.get('choices', [{}])[0].get('message', {}).get('content', '')
        
        return {
            'success': True,
            'ai_reply': ai_reply
        }
    except requests.exceptions.RequestException as e:
        logger.error(f"DeepSeek API调用失败: {e}")
        return {
            'success': False,
            'error': str(e)
        }

def parse_summary_response(content):
    """解析总结响应"""
    lines = content.split('\n')
    summary = ""
    keywords = []
    is_long_term = False
    
    for line in lines:
        line = line.strip()
        if line.startswith('总结：'):
            summary = line[3:].strip()
        elif line.startswith('关键词：'):
            keywords = [k.strip() for k in line[4:].split(',') if k.strip()]
        elif line.startswith('是否需要长期记忆：'):
            is_long_term = '是' in line
    
    # 如果没有解析到，使用默认值
    if not summary:
        summary = content[:200] + "..." if len(content) > 200 else content
    if not keywords:
        keywords = ['对话', '总结']
    
    return {
        'summary': summary,
        'keywords': keywords,
        'is_long_term': is_long_term
    }

@app.route('/api/health')
def health_check():
    """健康检查"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    try:
        # 加载已保存的数据
        storage.load_from_file('memory_data.json')
        
        # 启动应用
        print("=" * 50)
        print("AI长期存储系统 - 交互式服务器")
        print("=" * 50)
        print("访问地址: http://127.0.0.1:8080")
        print("按 Ctrl+C 停止服务")
        print("=" * 50)
        
        app.run(host='127.0.0.1', port=8080, debug=False)
    except KeyboardInterrupt:
        print("\n✓ 服务已停止")
        storage.save_to_file('memory_data.json')
    except Exception as e:
        print(f"✗ 启动失败: {e}")
        storage.save_to_file('memory_data.json')





























