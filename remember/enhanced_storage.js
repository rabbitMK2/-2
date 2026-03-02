// 增强的存储管理系统
class EnhancedStorageManager {
    constructor() {
        this.longTermStorage = [];
        this.tempStorage = [];
        this.sessionCounter = 0;
        this.backgroundTask = null;
        this.isRunning = false;
        this.serverBaseUrl = 'http://127.0.0.1:5002';
    }

    // 添加记忆到存储
    async addMemory(content, keywords, imageUrls = [], isLongTerm = false, sessionId = null) {
        const payload = {
            content: content,
            keywords: keywords,
            imageUrls: imageUrls,
            isLongTerm: isLongTerm,
            sessionId: sessionId,
            createdAt: new Date().toISOString()
        };

        const res = await fetch(`${this.serverBaseUrl}/memory`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        if (!res.ok) {
            throw new Error('Failed to add memory');
        }
        const data = await res.json();
        if (!data.success) {
            throw new Error(data.error || 'Failed to add memory');
        }
        const memory = data.memory;
        if (memory.isLongTerm) {
            this.longTermStorage.push(memory);
        } else {
            this.tempStorage.push(memory);
        }
        this._saveLocalMirror();
        return memory.id;
    }

    // 引用记忆
    async referenceMemory(memoryId) {
        const res = await fetch(`${this.serverBaseUrl}/memory/reference`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id: memoryId })
        });
        if (!res.ok) return false;
        const data = await res.json();
        if (!data.success) return false;

        // 同步本地缓存：以服务端为准，确保引用数与分区状态一致（可能触发升级）
        const updated = data.memory;
        this.longTermStorage = this.longTermStorage.filter(m => m.id !== updated.id);
        this.tempStorage = this.tempStorage.filter(m => m.id !== updated.id);
        if (updated.isLongTerm) {
            this.longTermStorage.push(updated);
        } else {
            this.tempStorage.push(updated);
        }
        try { await this.loadFromServer(); } catch (e) {}
        this._saveLocalMirror();
        return true;
    }

    // 转移到长期存储
    moveToLongTerm(memoryId) {
        return false;
    }

    // 搜索记忆
    async searchMemories(keywords) {
        const res = await fetch(`${this.serverBaseUrl}/search`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ keywords })
        });
        if (!res.ok) throw new Error('Search failed');
        return await res.json();
    }

    // 清理过期临时存储
    async cleanExpiredTempStorageByInterval(msInterval, force = false, ids = []) {
        const body = force ? { force_all: true } : (ids && ids.length ? { ids } : { ms_interval: msInterval });
        const res = await fetch(`${this.serverBaseUrl}/cleanup`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(body)
        });
        if (!res.ok) throw new Error('Cleanup failed');
        const data = await res.json();
        await this.loadFromServer();
        this._saveLocalMirror();
        return data.removed || 0;
    }

    // 启动后台任务
    startBackgroundTask() {
        if (this.isRunning) return;
        this.isRunning = true;
        this.backgroundTask = setInterval(() => {
            try {
            } catch (error) {
                console.error('后台任务错误:', error);
            }
        }, 60000);
    }

    // 停止后台任务
    stopBackgroundTask() {
        if (this.backgroundTask) {
            clearInterval(this.backgroundTask);
            this.backgroundTask = null;
        }
        this.isRunning = false;
    }

    // 从服务端加载并同步本地镜像
    async loadFromServer() {
        const res = await fetch(`${this.serverBaseUrl}/memories`);
        if (!res.ok) throw new Error('Failed to load memories');
        const data = await res.json();
        this.longTermStorage = Array.isArray(data.longTerm) ? data.longTerm : [];
        this.tempStorage = Array.isArray(data.temp) ? data.temp : [];
        this._saveLocalMirror();
    }

    // 获取统计信息
    async getStats() {
        const res = await fetch(`${this.serverBaseUrl}/stats`);
        if (!res.ok) {
            return {
                longTermCount: this.longTermStorage.length,
                tempCount: this.tempStorage.length,
                totalKeywords: [...new Set([...this.longTermStorage, ...this.tempStorage].flatMap(m => m.keywords))].length
            };
        }
        return await res.json();
    }

    // 清空所有数据
    async clearAll() {
        const res = await fetch(`${this.serverBaseUrl}/clear_all`, { method: 'POST' });
        if (!res.ok) throw new Error('Failed to clear');
        this.longTermStorage = [];
        this.tempStorage = [];
        this._saveLocalMirror();
    }

    async deleteMemory(id) {
        const res = await fetch(`${this.serverBaseUrl}/memory/delete`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id })
        });
        if (!res.ok) throw new Error('Failed to delete');
        this.longTermStorage = this.longTermStorage.filter(m => m.id !== id);
        this.tempStorage = this.tempStorage.filter(m => m.id !== id);
        this._saveLocalMirror();
        return true;
    }

    _saveLocalMirror() {
        try {
            const payload = {
                longTerm: this.longTermStorage,
                temp: this.tempStorage,
                savedAt: new Date().toISOString()
            };
            localStorage.setItem('remember_mirror', JSON.stringify(payload));
        } catch (e) {
            // ignore
        }
    }
}
