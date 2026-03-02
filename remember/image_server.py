import os
import uuid
from flask import Flask, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
# from PIL import Image  # 暂时注释掉Pillow依赖
import logging
from config import UPLOAD_FOLDER, ALLOWED_EXTENSIONS, MAX_CONTENT_LENGTH

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ImageServer:
    def __init__(self):
        self.app = Flask(__name__)
        self.app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
        self.app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH
        
        # 确保上传目录存在
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        
        self._setup_routes()
    
    def _setup_routes(self):
        """设置路由"""
        
        @self.app.route('/upload', methods=['POST'])
        def upload_file():
            """上传图片文件"""
            try:
                if 'file' not in request.files:
                    return jsonify({'error': '没有文件'}), 400
                
                file = request.files['file']
                if file.filename == '':
                    return jsonify({'error': '没有选择文件'}), 400
                
                if file and self._allowed_file(file.filename):
                    # 生成唯一文件名
                    filename = secure_filename(file.filename)
                    name, ext = os.path.splitext(filename)
                    unique_filename = f"{name}_{uuid.uuid4().hex[:8]}{ext}"
                    
                    # 保存文件
                    file_path = os.path.join(self.app.config['UPLOAD_FOLDER'], unique_filename)
                    file.save(file_path)
                    
                    # 处理图片（压缩、格式转换等）
                    processed_path = self._process_image(file_path)
                    
                    # 返回URL
                    image_url = f"/uploads/{os.path.basename(processed_path)}"
                    
                    return jsonify({
                        'success': True,
                        'url': image_url,
                        'filename': unique_filename
                    })
                else:
                    return jsonify({'error': '不支持的文件类型'}), 400
                    
            except Exception as e:
                logger.error(f"上传文件时出错: {e}")
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/uploads/<filename>')
        def uploaded_file(filename):
            """提供上传文件的访问"""
            try:
                return send_from_directory(self.app.config['UPLOAD_FOLDER'], filename)
            except Exception as e:
                logger.error(f"访问文件时出错: {e}")
                return jsonify({'error': '文件不存在'}), 404
        
        @self.app.route('/health')
        def health_check():
            """健康检查"""
            return jsonify({'status': 'healthy'})
    
    def _allowed_file(self, filename):
        """检查文件类型是否允许"""
        return '.' in filename and \
               filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
    
    def _process_image(self, file_path):
        """处理图片（暂时跳过Pillow处理）"""
        try:
            # 暂时跳过图片处理，直接返回原文件路径
            # 后续可以添加Pillow处理功能
            return file_path
                
        except Exception as e:
            logger.error(f"处理图片时出错: {e}")
            return file_path
    
    def run(self, host='0.0.0.0', port=5001, debug=True):
        """运行图片服务器"""
        self.app.run(host=host, port=port, debug=debug)

# 如果直接运行此文件
if __name__ == '__main__':
    server = ImageServer()
    server.run()
