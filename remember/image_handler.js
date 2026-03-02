// 图片处理模块
class ImageHandler {
    constructor() {
        this.uploadedImages = [];
        this.imageServerUrl = 'http://127.0.0.1:5002';
        this.allowedTypes = ['image/', 'video/'];
    }

    // 处理图片上传
    async handleImageUpload(files) {
        const imagePreview = document.getElementById('imagePreview');
        const uploadedImages = [];
        
        for (let file of files) {
            if (this.allowedTypes.some(p => file.type.startsWith(p))) {
                try {
                    // 创建图片URL
                    const savedPath = await this.uploadImageToServer(file);
                    if (savedPath) {
                        uploadedImages.push({
                            file: file,
                            url: savedPath,
                            name: file.name
                        });
                        
                        // 显示预览（图片或视频）
                        this.showMediaPreview(URL.createObjectURL(file), file.type, imagePreview, savedPath);
                    }
                } catch (error) {
                    console.error('图片上传失败:', error);
                    this.showMediaPreview(URL.createObjectURL(file), file.type, imagePreview);
                }
            }
        }
        
        this.uploadedImages = uploadedImages;
        return uploadedImages;
    }

    // 上传图片到服务器
    async uploadImageToServer(file) {
        try {
            const formData = new FormData();
            formData.append('file', file);

            const response = await fetch(`${this.imageServerUrl}/media/upload`, {
                method: 'POST',
                body: formData
            });
            
            if (response.ok) {
                const result = await response.json();
                return result.path;
            } else {
                return '';
            }
        } catch (error) {
            console.warn('媒体上传不可用:', error);
            return '';
        }
    }

    // 预览媒体
    showMediaPreview(url, mimeType, container, savedPath = '') {
        const wrapper = document.createElement('div');
        Object.assign(wrapper.style, { display: 'inline-block', margin: '5px', maxWidth: '260px' });

        let mediaEl = null;
        if (mimeType.startsWith('image/')) {
            mediaEl = document.createElement('img');
            mediaEl.src = url;
            Object.assign(mediaEl.style, { width: '240px', height: '160px', objectFit: 'cover', borderRadius: '8px', border: '2px solid #e9ecef', cursor: 'pointer', display: 'block' });
        } else if (mimeType.startsWith('video/')) {
            mediaEl = document.createElement('video');
            mediaEl.src = url;
            mediaEl.controls = true;
            Object.assign(mediaEl.style, { width: '240px', height: '160px', objectFit: 'cover', borderRadius: '8px', border: '2px solid #e9ecef', cursor: 'pointer', display: 'block' });
        }
        if (!mediaEl) return;

        const pathLabel = document.createElement('div');
        Object.assign(pathLabel.style, { width: '240px', wordBreak: 'break-all', whiteSpace: 'normal', fontSize: '12px', color: '#555', marginTop: '6px' });
        // 查找对应的已保存路径
        let pathText = savedPath;
        if (!pathText) {
            const saved = this.uploadedImages.find(x => x.file && x.file.name && (url.includes(encodeURIComponent(x.file.name)) || url.includes(x.file.name)));
            pathText = saved && saved.url ? saved.url : '';
        }
        pathLabel.textContent = pathText || '未上传或路径未知';

        const removeBtn = document.createElement('button');
        removeBtn.textContent = '取消选择';
        Object.assign(removeBtn.style, { marginTop: '6px', padding: '4px 8px', fontSize: '12px', cursor: 'pointer' });
        removeBtn.onclick = () => {
            wrapper.remove();
            if (savedPath) {
                this.uploadedImages = this.uploadedImages.filter(x => x.url !== savedPath);
            }
        };

        wrapper.appendChild(mediaEl);
        wrapper.appendChild(pathLabel);
        container.appendChild(wrapper);
        wrapper.appendChild(removeBtn);
    }

    // 获取图片URLs作为关键词
    getImageUrlsAsKeywords() {
        return this.uploadedImages.map(img => img.url);
    }

    // 清空图片
    clearImages() {
        this.uploadedImages = [];
        const imagePreview = document.getElementById('imagePreview');
        if (imagePreview) {
            imagePreview.innerHTML = '';
        }
    }

    // 检查图片服务器状态
    async checkServerStatus() {
        try {
            const response = await fetch(`${this.imageServerUrl}/health`);
            return response.ok;
        } catch (error) {
            return false;
        }
    }
}





























