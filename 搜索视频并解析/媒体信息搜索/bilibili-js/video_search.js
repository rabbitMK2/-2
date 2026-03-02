/**
 * B站视频搜索功能
 * 基于 JavaScript 的B站API调用
 */

const axios = require('axios');
const crypto = require('crypto');

class BilibiliVideoSearcher {
    constructor() {
        this.baseURL = 'https://api.bilibili.com';
        this.searchResults = [];
    }

    /**
     * 搜索视频
     * @param {string} keyword - 搜索关键词
     * @param {number} page - 页码
     * @param {number} pageSize - 每页数量
     * @returns {Promise<Array>} 搜索结果列表
     */
    async searchVideos(keyword, page = 1, pageSize = 20) {
        try {
            const url = `${this.baseURL}/x/web-interface/search/type`;
            const params = {
                search_type: 'video',
                keyword: keyword,
                page: page,
                pagesize: pageSize,
                order: 'totalrank',
                duration: 0,
                tids_1: 0
            };

            const response = await axios.get(url, { params });
            const data = response.data;

            if (data.code === 0) {
                const videos = data.data.result.map(item => ({
                    bvid: item.bvid,
                    title: item.title,
                    author: item.author,
                    description: item.description,
                    duration: item.duration,
                    playCount: item.play,
                    likeCount: item.like,
                    coinCount: item.coin,
                    favoriteCount: item.favorite,
                    shareCount: item.share,
                    replyCount: item.reply,
                    pic: item.pic,
                    pubdate: item.pubdate,
                    tag: item.tag,
                    tname: item.tname,
                    url: `https://www.bilibili.com/video/${item.bvid}`  // 添加完整URL
                }));

                this.searchResults = videos;
                return videos;
            } else {
                console.error('搜索失败:', data.message);
                return [];
            }
        } catch (error) {
            console.error('搜索出错:', error.message);
            return [];
        }
    }

    /**
     * 获取视频详细信息
     * @param {string} bvid - 视频BV号
     * @returns {Promise<Object>} 视频详细信息
     */
    async getVideoDetail(bvid) {
        try {
            const url = `${this.baseURL}/x/web-interface/view`;
            const params = { bvid: bvid };

            const response = await axios.get(url, { params });
            const data = response.data;

            if (data.code === 0) {
                return data.data;
            } else {
                console.error('获取视频详情失败:', data.message);
                return {};
            }
        } catch (error) {
            console.error('获取视频详情出错:', error.message);
            return {};
        }
    }

    /**
     * 获取视频统计数据
     * @param {string} bvid - 视频BV号
     * @returns {Promise<Object>} 视频统计数据
     */
    async getVideoStat(bvid) {
        try {
            const url = `${this.baseURL}/x/web-interface/archive/stat`;
            const params = { bvid: bvid };

            const response = await axios.get(url, { params });
            const data = response.data;

            if (data.code === 0) {
                return data.data;
            } else {
                console.error('获取视频统计失败:', data.message);
                return {};
            }
        } catch (error) {
            console.error('获取视频统计出错:', error.message);
            return {};
        }
    }

    /**
     * 保存搜索结果到文件
     * @param {string} filename - 文件名
     */
    saveResultsToFile(filename = 'search_results.json') {
        try {
            const fs = require('fs');
            fs.writeFileSync(filename, JSON.stringify(this.searchResults, null, 2), 'utf8');
            console.log(`搜索结果已保存到 ${filename}`);
        } catch (error) {
            console.error('保存文件出错:', error.message);
        }
    }

    /**
     * 格式化搜索结果用于显示
     * @param {Array} results - 搜索结果
     * @param {number} limit - 显示数量限制
     */
    displayResults(results, limit = 5) {
        if (results.length === 0) {
            console.log('没有找到相关视频');
            return;
        }

        console.log(`\n找到 ${results.length} 个视频:`);
        results.slice(0, limit).forEach((video, index) => {
            console.log(`${index + 1}. ${video.title}`);
            console.log(`   作者: ${video.author}`);
            console.log(`   播放量: ${video.playCount}`);
            console.log(`   时长: ${video.duration}`);
            console.log(`   BV号: ${video.bvid}`);
            console.log(`   链接: ${video.url}`);
            console.log('-'.repeat(50));
        });
    }
}

// 主函数 - 示例用法
async function main() {
    const searcher = new BilibiliVideoSearcher();
    
    // 从命令行参数获取搜索关键词，如果没有则使用默认值
    const keyword = process.argv[2] || '编程教程';
    
    console.log(`正在搜索: ${keyword}`);
    const results = await searcher.searchVideos(keyword);
    
    if (results.length > 0) {
        searcher.displayResults(results);
        searcher.saveResultsToFile();
    } else {
        console.log('没有找到相关视频');
    }
}

// 如果直接运行此文件，则执行主函数
if (require.main === module) {
    main().catch(console.error);
}

module.exports = BilibiliVideoSearcher;
