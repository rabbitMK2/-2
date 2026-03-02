#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动去重向量数据库测试系统
添加文章时自动检测相似度，如果超过阈值则返回相似文章
"""

import numpy as np
from typing import List, Tuple, Dict
from datetime import datetime

# 多篇不同主题的测试文章
ARTICLES = {
    "ai_1": {
        "title": "人工智能在现代社会中的应用",
        "content": """人工智能（AI）已经成为21世纪最重要的技术之一。从智能手机的语音助手到自动驾驶汽车，
从医疗诊断到金融风险管理，AI技术正在深刻改变我们的生活方式和工作模式。

机器学习和深度学习是人工智能的核心技术。通过分析大量数据，机器可以学习模式并做出
智能决策。自然语言处理让计算机能够理解和生成人类语言，这使得AI助手能够与用户进行
自然对话。

在商业领域，AI帮助企业优化供应链管理、预测市场趋势、提供个性化推荐服务。在医疗领域，
AI辅助医生进行疾病诊断、药物研发和手术规划。在教育领域，AI提供个性化学习路径和
智能评估系统。

然而，AI的发展也带来了一些挑战。数据隐私、算法偏见、就业影响等问题需要社会各界的
共同关注和解决。我们需要在推动AI技术发展的同时，确保其造福全人类。"""
    },
    
    "ai_2": {
        "title": "人工智能技术的挑战与机遇",
        "content": """人工智能技术飞速发展，为各行各业带来了前所未有的机遇和挑战。深度学习算法的突破
使得计算机在图像识别、语音识别等任务上的表现已经超越人类专家。

在金融行业，AI技术用于风险评估、欺诈检测和算法交易。在交通运输领域，自动驾驶技术
正在逐步商业化应用，有望大幅减少交通事故和交通拥堵。在制造业，AI驱动的智能制造
提高了生产效率和产品质量。

但人工智能的发展也面临诸多挑战。首先是数据质量和不完整性问题，AI系统需要高质量、
大规模的训练数据才能发挥最佳性能。其次是算法的可解释性，许多深度学习模型被称为
"黑盒"，难以理解其决策过程。

另外，AI技术的广泛应用也引发了伦理和社会问题。隐私保护、数据安全、算法歧视等问题
需要技术专家、政策制定者和公众共同探讨解决。未来，我们需要建立更完善的AI治理
框架，确保AI技术朝着有利于人类社会发展的方向前进。"""
    },
    
    "blockchain_1": {
        "title": "区块链技术的原理与应用",
        "content": """区块链是一种分布式账本技术，通过密码学和共识机制确保数据的安全性和不可篡改性。
每个区块都包含前一个区块的哈希值，形成一条不可断裂的链式结构。

区块链的核心特点包括去中心化、透明性和不可篡改性。这些特性使得区块链技术在金融、
供应链、物联网等领域有着广泛的应用前景。

在金融领域，区块链可以实现快速、低成本的跨境支付，减少中间环节和交易成本。加密货币
如比特币、以太坊等，展示了区块链在数字货币领域的应用潜力。

在供应链管理中，区块链可以追踪产品从生产到销售的每一个环节，确保产品的真实性和
可追溯性。这对食品安全、奢侈品防伪等场景尤为重要。

然而，区块链技术也存在一些挑战，如高能耗、扩容问题和监管不确定性。未来需要在技术
创新和实际应用之间找到平衡点。"""
    },
    
    "cloud_1": {
        "title": "云计算架构与实施",
        "content": """云计算是一种基于互联网的计算方式，通过虚拟化技术将计算资源、存储资源和应用服务
提供给用户。云计算具有弹性伸缩、按需付费、高可用性等特点。

云计算的三种服务模式包括基础设施即服务（IaaS）、平台即服务（PaaS）和软件即服务（SaaS）。
企业可以根据自身需求选择不同的服务模式。

在基础设施层面，云计算使用虚拟化技术将物理服务器抽象为虚拟资源，提高了资源利用率。
容器技术如Docker和Kubernetes进一步简化了应用的部署和管理。

云计算的安全性和数据隐私是企业关注的重点。服务提供商需要在安全防护、数据加密、
访问控制等方面投入大量资源，确保用户数据的安全。

随着5G和边缘计算的发展，云计算正在向分布式、边缘化方向发展。混合云和多云策略
成为企业的主流选择。"""
    },
    
    "iot_1": {
        "title": "物联网系统的设计与部署",
        "content": """物联网（IoT）是指通过传感器、网络和设备连接，实现物理世界与数字世界的互联互通。
物联网系统通常包括感知层、网络层和应用层三个层次。

在感知层，各种传感器收集环境数据，如温度、湿度、光照等。这些传感器可以是部署在
工厂中的工业传感器，也可以是智能家居中的智能设备。

网络层负责数据传输，可以是无线网络如WiFi、蓝牙、LoRa等，也可以是有线网络。
物联网通信协议如MQTT、CoAP等为设备间通信提供了标准化方案。

应用层则负责数据处理和业务逻辑。物联网数据通常具有海量、实时、多样化的特点，
需要大数据技术和人工智能算法进行分析处理。

物联网的安全挑战包括设备安全、数据安全和隐私保护。设备制造商和系统集成商需要
在设计和实施阶段就考虑安全因素。"""
    },
    
    "cybersecurity_1": {
        "title": "网络安全防护策略与实践",
        "content": """网络安全是数字化时代面临的重要挑战。随着网络攻击手段的不断升级，企业和个人都
需要采取有效的防护措施。

常见的网络攻击包括恶意软件、网络钓鱼、DDoS攻击、数据泄露等。这些攻击可能造成
巨大的经济损失和声誉损害。

防护策略包括多层防护、安全培训、定期更新和备份等。防火墙、入侵检测系统（IDS）、
入侵防护系统（IPS）等工具构成了多层防护体系。

零信任架构成为网络安全的新趋势，其核心理念是"永不信任，始终验证"。每个访问请求
都需要经过身份验证和授权。

随着远程办公和云计算的普及，网络安全边界正在消失。企业需要实施更细粒度的访问
控制和安全监控。人工智能和机器学习突破也在网络安全防护中发挥越来越重要的作用。"""
    }
}


class AutoDedupVectorDB:
    """自动去重向量数据库"""
    
    def __init__(self, dim: int = 128, threshold: float = 0.7):
        self.dim = dim
        self.threshold = threshold
        self.documents = []
        self.vectors = []
        self.id_counter = 0
    
    def _text_to_vector(self, text: str) -> List[float]:
        """将文本转换为向量"""
        vector = [0.0] * self.dim
        
        text_lower = text.lower()
        chars = set(text_lower)
        words = text_lower.split()
        
        unique_chars = len(chars) / max(len(text_lower), 1)
        word_count = len(words)
        avg_word_len = sum(len(w) for w in words) / max(len(words), 1)
        
        vector[0] = unique_chars
        vector[1] = word_count / 100.0
        vector[2] = avg_word_len / 20.0
        
        keywords = ['人工智能', 'ai', '技术', '机器', '学习', '数据', '算法', '智能', 
                   '系统', '应用', '挑战', '发展', '深度', '医疗', '金融', '汽车',
                   '区块链', '云', '计算', '物联', '安全', '网络', '防护']
        for i, keyword in enumerate(keywords):
            if i + 3 < self.dim:
                vector[i + 3] = text_lower.count(keyword) / len(words) if words else 0
        
        for i, char in enumerate('abcdefghijklmnopqrstuvwxyz'):
            if i + 19 < self.dim:
                vector[i + 19] = text_lower.count(char) / max(len(text_lower), 1) * 100
        
        for i in range(len(vector)):
            if vector[i] == 0.0:
                vector[i] = hash(text + str(i)) % 1000 / 10000.0
        
        norm = np.linalg.norm(vector)
        if norm > 0:
            vector = list(np.array(vector) / norm)
        
        return vector
    
    def add_document_with_check(self, title: str, content: str) -> Dict:
        """添加文档前先检查相似度"""
        query_vector = np.array(self._text_to_vector(content))
        similar_docs = []
        
        # 检查与现有文档的相似度
        for i, vec in enumerate(self.vectors):
            dot_product = np.dot(query_vector, vec)
            norm_query = np.linalg.norm(query_vector)
            norm_vec = np.linalg.norm(vec)
            similarity = dot_product / (norm_query * norm_vec)
            
            if similarity > self.threshold:
                similar_docs.append({
                    'doc': self.documents[i],
                    'similarity': float(similarity)
                })
        
        result = {
            'added': False,
            'similar_count': len(similar_docs),
            'similar_documents': similar_docs
        }
        
        # 如果没有高相似度文档，则添加
        if len(similar_docs) == 0:
            vector = self._text_to_vector(content)
            doc_id = self.id_counter
            self.id_counter += 1
            
            self.documents.append({
                'id': doc_id,
                'title': title,
                'content': content,
                'timestamp': datetime.now().isoformat(),
                'word_count': len(content.split())
            })
            self.vectors.append(np.array(vector))
            
            result['added'] = True
            result['doc_id'] = doc_id
        
        return result
    
    def get_all_documents(self):
        """获取所有文档"""
        return self.documents.copy()
    
    def count(self) -> int:
        """返回文档数量"""
        return len(self.documents)


class AutoDedupTestSuite:
    """自动去重测试套件"""
    
    def __init__(self):
        self.db = AutoDedupVectorDB(threshold=0.7)
        self.results = []
    
    def _add_result(self, step, success, expected=None, actual=None, details=None, similar_docs=None):
        self.results.append({
            'step': step,
            'success': success,
            'expected': str(expected) if expected is not None else None,
            'actual': str(actual) if actual is not None else None,
            'details': str(details) if details is not None else None,
            'similar_documents': similar_docs if similar_docs else None,
            'timestamp': datetime.now().isoformat()
        })
    
    def test_insert_unique(self, article_key: str):
        """测试插入独特文章"""
        try:
            article = ARTICLES[article_key]
            result = self.db.add_document_with_check(article['title'], article['content'])
            
            if result['added']:
                self._add_result(
                    "插入独特文章",
                    True,
                    f"成功插入文章: {article['title']}",
                    f"文章已添加，ID: {result['doc_id']}",
                    f"相似文档数: {result['similar_count']}",
                    result['similar_documents']
                )
            else:
                self._add_result(
                    "插入独特文章",
                    False,
                    f"插入文章: {article['title']}",
                    "发现相似文章，未插入",
                    f"找到 {result['similar_count']} 篇相似文档（相似度>0.7）",
                    result['similar_documents']
                )
            
            return True
        except Exception as e:
            self._add_result(
                "插入独特文章",
                False,
                "插入成功",
                "插入失败",
                error=str(e)
            )
            return False
    
    def run_insertion_test(self, article_keys: List[str]):
        """运行插入测试"""
        self.results = []
        
        for key in article_keys:
            article = ARTICLES[key]
            self.test_insert_unique(key)
        
        return self.results
    
    def get_all_results(self):
        """获取所有文档"""
        docs = self.db.get_all_documents()
        return {
            'count': len(docs),
            'documents': docs
        }
    
    def get_summary(self):
        """获取摘要"""
        if not self.results:
            return "没有测试结果"
        
        total = len(self.results)
        added = sum(1 for r in self.results if r.get('added', True))
        blocked = total - added
        
        summary = f"总测试数: {total}, 成功插入: {added}, 被阻止: {blocked}"
        
        return summary


if __name__ == "__main__":
    print("=" * 60)
    print("自动去重向量数据库测试系统")
    print("相似度阈值: 0.7")
    print("=" * 60)
    
    suite = AutoDedupTestSuite()
    suite.run_insertion_test(['ai_1', 'ai_1', 'blockchain_1', 'cloud_1'])
    
    print(suite.get_summary())

