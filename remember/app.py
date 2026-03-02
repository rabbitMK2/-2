from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
import logging
from datetime import datetime
import threading
import time

from graph_storage import GraphStorage
from ai_processor import AIProcessor
from config import HOST, PORT, DEBUG, UPLOAD_FOLDER

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 创建Flask应用
app = Flask(__name__)
CORS(app)

# 初始化组件
storage = GraphStorage()
ai_processor = AIProcessor()

# 确保上传目录存在
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# 测试数据
TEST_DATA = {
    "text": "请帮我记住今天学习了Python编程，特别是Flask框架的使用。",
    "images": []
}

@app.route('/')
def index():
    """主页面（切换到“主页面”）"""
    return render_template('主页面.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """处理聊天请求"""
    try:
        data = request.get_json()
        user_input = data.get('message', '')
        image_paths = data.get('images', [])
        
        if not user_input:
            return jsonify({'error': '消息不能为空'}), 400
        
        # 处理对话
        result = ai_processor.process_conversation(user_input, image_paths)
        
        if result['success']:
            # 存储记忆
            memory_id = storage.add_memory(
                content=result['summary'],
                keywords=result['keywords'],
                image_urls=result['image_urls'],
                is_long_term=result['is_long_term']
            )
            # 目录登记（id 与 关键词）
            try:
                _append_to_catalog(memory_id, result['keywords'])
            except Exception:
                pass
            
            # 引用记忆
            storage.reference_memory(memory_id)
            
            return jsonify({
                'success': True,
                'ai_reply': result['ai_reply'],
                'memory_id': memory_id,
                'summary': result['summary'],
                'keywords': result['keywords'],
                'image_urls': result['image_urls']
            })
        else:
            return jsonify({'error': result['error']}), 500
            
    except Exception as e:
        logger.error(f"聊天处理错误: {e}")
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

@app.route('/api/memories_by_ids', methods=['POST'])
def memories_by_ids():
    """根据多个ID查询记忆，支持中英文逗号分隔字符串或数组"""
    try:
        data = request.get_json() or {}
        ids_raw = data.get('ids')
        ids = []
        if isinstance(ids_raw, list):
            ids = [str(x).strip() for x in ids_raw if str(x).strip()]
        elif isinstance(ids_raw, str):
            ids = [s.strip() for s in ids_raw.replace('、', ',').replace('，', ',').split(',') if s.strip()]
        else:
            ids = []

        if not ids:
            return jsonify({'success': True, 'results': [], 'count': 0})

        results = storage.get_memories_by_ids(ids)
        return jsonify({'success': True, 'results': results, 'count': len(results)})
    except Exception as e:
        logger.error(f"按ID查询错误: {e}")
        return jsonify({'error': str(e)}), 500

CATALOG_FILE = '目录.txt'

def _append_to_catalog(memory_id: str, keywords):
    try:
        kws = keywords or []
        line = f"{memory_id}\t{','.join([str(k) for k in kws])}\n"
        with open(CATALOG_FILE, 'a', encoding='utf-8') as f:
            f.write(line)
    except Exception as e:
        logger.error(f"写入目录失败: {e}")

def _remove_from_catalog(memory_id: str):
    try:
        if not os.path.exists(CATALOG_FILE):
            return
        with open(CATALOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        with open(CATALOG_FILE, 'w', encoding='utf-8') as f:
            for line in lines:
                if not line.startswith(f"{memory_id}\t"):
                    f.write(line)
    except Exception as e:
        logger.error(f"更新目录失败: {e}")

@app.route('/api/memory/delete', methods=['POST'])
def delete_memory():
    """删除记忆，并同步更新目录.txt"""
    try:
        data = request.get_json() or {}
        memory_id = str(data.get('id', '')).strip()
        if not memory_id:
            return jsonify({'error': '缺少id'}), 400
        ok = storage.delete_memory(memory_id)
        if ok:
            _remove_from_catalog(memory_id)
            return jsonify({'success': True})
        return jsonify({'error': '未找到此记忆'}), 404
    except Exception as e:
        logger.error(f"删除记忆错误: {e}")
        return jsonify({'error': str(e)}), 500

def _extract_https_urls_from_text(text: str):
    text = text or ''
    parts = text.split('https://')
    urls = []
    for p in parts[1:]:
        # 截断到第一个空白或换行或中文逗号/英文逗号
        stop_chars = ['\n', '\r', ' ', '\t', '，', ',', '；', ';']
        end = len(p)
        for ch in stop_chars:
            idx = p.find(ch)
            if idx != -1:
                end = min(end, idx)
        url = 'https://' + p[:end].strip()
        if url:
            urls.append(url)
    # 去重并保序
    seen = set()
    uniq = []
    for u in urls:
        if u not in seen:
            seen.add(u)
            uniq.append(u)
    return uniq

@app.route('/api/ingest_chatlog', methods=['POST'])
def ingest_chatlog():
    """接收完整聊天记录文本+图片URL字符串，生成总结/关键词并存储；更新目录.txt"""
    try:
        data = request.get_json() or {}
        chat_log = data.get('chat_log', '').strip()
        image_urls_text = data.get('image_urls_text', '')
        image_urls = _extract_https_urls_from_text(image_urls_text)

        if not chat_log:
            return jsonify({'error': '聊天记录不能为空'}), 400

        # 直接调用AI总结（使用AIProcessor的总结能力）
        ai_summary_req = [
            {"role": "system", "content": "你是一个专业的对话总结与关键词提取助手。"},
            {"role": "user", "content": f"请对以下聊天记录进行总结并提取关键词：\n\n{chat_log}\n\n请按以下格式回复：\n总结：[总结]\n关键词：[用逗号分隔]\n是否需要长期记忆：[是/否]"}
        ]
        # 走已有调用链
        resp = ai_processor._call_deepseek_api(ai_summary_req)
        if resp:
            content = resp.get('choices', [{}])[0].get('message', {}).get('content', '')
            parsed = ai_processor._parse_summary_response(content, image_urls)
        else:
            # 备用：简单总结
            parsed = {
                'summary': chat_log[:200] + ('...' if len(chat_log) > 200 else ''),
                'keywords': ['聊天', '总结'],
                'is_long_term': False,
                'image_urls': image_urls
            }

        # 存储记忆（不把图片URL放入关键词，仅放入 image_urls 字段；关键词仅保存文本）
        memory_id = storage.add_memory(
            content=parsed['summary'],
            keywords=parsed['keywords'],
            image_urls=image_urls,
            is_long_term=parsed.get('is_long_term', False)
        )

        # 维护目录
        _append_to_catalog(memory_id, parsed['keywords'])

        return jsonify({
            'success': True,
            'memory_id': memory_id,
            'summary': parsed['summary'],
            'keywords': parsed['keywords'],
            'image_urls': image_urls,
            'is_long_term': parsed.get('is_long_term', False)
        })
    except Exception as e:
        logger.error(f"日志接收存储错误: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/new_session', methods=['POST'])
def new_session():
    """开始新会话"""
    try:
        # 总结当前会话
        session_summary = ai_processor.start_new_session()
        
        if session_summary['success']:
            # 存储会话总结
            memory_id = storage.add_memory(
                content=session_summary['summary'],
                keywords=session_summary['keywords'],
                is_long_term=True  # 会话总结总是长期存储
            )
            try:
                _append_to_catalog(memory_id, session_summary['keywords'])
            except Exception:
                pass
            
            return jsonify({
                'success': True,
                'summary': session_summary['summary'],
                'keywords': session_summary['keywords'],
                'memory_id': memory_id
            })
        else:
            return jsonify({'error': '会话总结失败'}), 500
            
    except Exception as e:
        logger.error(f"新会话错误: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/test', methods=['POST'])
def test():
    """测试功能"""
    try:
        # 使用测试数据
        result = ai_processor.process_conversation(TEST_DATA['text'], TEST_DATA['images'])
        
        if result['success']:
            # 存储测试记忆
            memory_id = storage.add_memory(
                content=result['summary'],
                keywords=result['keywords'],
                image_urls=result['image_urls'],
                is_long_term=result['is_long_term']
            )
            try:
                _append_to_catalog(memory_id, result['keywords'])
            except Exception:
                pass
            
            return jsonify({
                'success': True,
                'message': '测试完成',
                'ai_reply': result['ai_reply'],
                'memory_id': memory_id,
                'summary': result['summary'],
                'keywords': result['keywords']
            })
        else:
            return jsonify({'error': result['error']}), 500
            
    except Exception as e:
        logger.error(f"测试错误: {e}")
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

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """上传图片文件"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': '没有文件'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': '没有选择文件'}), 400
        
        # 保存文件
        filename = file.filename
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)
        
        # 返回URL
        image_url = f"/uploads/{filename}"
        
        return jsonify({
            'success': True,
            'url': image_url,
            'filename': filename
        })
        
    except Exception as e:
        logger.error(f"上传文件错误: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """提供上传文件的访问"""
    try:
        return send_from_directory(UPLOAD_FOLDER, filename)
    except Exception as e:
        logger.error(f"访问文件错误: {e}")
        return jsonify({'error': '文件不存在'}), 404

@app.route('/api/health')
def health_check():
    """健康检查"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

# 错误处理
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': '页面不存在'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': '服务器内部错误'}), 500

def cleanup_on_exit():
    """程序退出时的清理工作"""
    try:
        storage.save_to_file('memory_data.json')
        storage.stop()
        logger.info("数据已保存，程序正常退出")
    except Exception as e:
        logger.error(f"清理时出错: {e}")

if __name__ == '__main__':
    try:
        # 加载已保存的数据
        storage.load_from_file('memory_data.json')
        
        # 注册退出处理
        import atexit
        atexit.register(cleanup_on_exit)
        
        # 启动应用
        app.run(host=HOST, port=PORT, debug=DEBUG)
    except KeyboardInterrupt:
        cleanup_on_exit()
    except Exception as e:
        logger.error(f"应用启动失败: {e}")
        cleanup_on_exit()

