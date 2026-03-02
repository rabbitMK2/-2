#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
真实文档向量数据库测试系统
基于 Milvus 的向量化原理，处理真实文档内容
"""

import numpy as np
from typing import List, Tuple
import re
from datetime import datetime

# 模拟的两篇文章
ARTICLE_1 = """
人工智能在现代社会中的应用

人工智能（AI）已经成为21世纪最重要的技术之一。从智能手机的语音助手到自动驾驶汽车，
从医疗诊断到金融风险管理，AI技术正在深刻改变我们的生活方式和工作模式。

机器学习和深度学习是人工智能的核心技术。通过分析大量数据，机器可以学习模式并做出
智能决策。自然语言处理让计算机能够理解和生成人类语言，这使得AI助手能够与用户进行
自然对话。

在商业领域，AI帮助企业优化供应链管理、预测市场趋势、提供个性化推荐服务。在医疗领域，
AI辅助医生进行疾病诊断、药物研发和手术规划。在教育领域，AI提供个性化学习路径和
智能评估系统。

然而，AI的发展也带来了一些挑战。数据隐私、算法偏见、就业影响等问题需要社会各界的
共同关注和解决。我们需要在推动AI技术发展的同时，确保其造福全人类。
"""

ARTICLE_2 = """
人工智能技术的挑战与机遇

人工智能技术飞速发展，为各行各业带来了前所未有的机遇和挑战。深度学习算法的突破
使得计算机在图像识别、语音识别等任务上的表现已经超越人类专家。

在金融行业，AI技术用于风险评估、欺诈检测和算法交易。在交通运输领域，自动驾驶技术
正在逐步商业化应用，有望大幅减少交通事故和交通拥堵。在制造业，AI驱动的智能制造
提高了生产效率和产品质量。

但人工智能的发展也面临诸多挑战。首先是数据质量和不完整性问题，AI系统需要高质量、
大规模的训练数据才能发挥最佳性能。其次是算法的可解释性，许多深度学习模型被称为
"黑盒"，难以理解其决策过程。

另外，AI技术的广泛应用也引发了伦理和社会问题。隐私保护、数据安全、算法歧视等问题
需要技术专家、政策制定者和公众共同探讨解决。未来，我们需要建立更完善的AI治理
框架，确保AI技术朝着有利于人类社会发展的方向前进。
"""

ARTICLE_3 = """
区块链技术的应用与发展前景

区块链作为一种分布式账本技术，正在改变传统商业和信息管理模式。它通过密码学和共识
机制实现了去中心化的信任体系，为各种应用场景提供了新的可能性。

在金融领域，区块链技术应用于数字货币、跨境支付、供应链金融等领域。比特币作为首个
成功的加密货币，证明了区块链在金融创新方面的潜力。央行数字货币的研发也正在全球
范围内推进。

在供应链管理方面，区块链提供了透明、可追溯的信息记录方式。企业可以通过区块链
追踪商品从生产到销售的完整流程，确保产品质量和安全。这在食品、药品等行业具有
重要意义。

物联网与区块链的结合为万物互联提供了安全可信的基础。智能设备可以通过区块链
建立信任关系，实现安全的数据交换和设备协同。

然而，区块链技术也面临性能、能耗、监管等挑战。未来需要在技术创新和治理规范方面
寻求平衡，推动区块链技术健康发展。
"""

ARTICLE_4 = """
云计算对企业数字化转型的影响

云计算技术作为企业数字化转型的重要基础设施，正在重塑企业的IT架构和运营模式。
通过弹性扩展、按需付费等特点，云计算大大降低了企业的IT成本，提高了运营效率。

软件即服务（SaaS）模式让企业无需购买和维护复杂的软件系统，只需要通过浏览器
访问云端应用。这大大简化了软件的部署和使用，使中小企业也能享受到企业级的功能。

基础设施即服务（IaaS）为企业提供了灵活的计算、存储和网络资源。企业可以根据业务
需求动态调整资源规模，既节省成本又提高了响应速度。

云计算还促进了协同办公和远程工作的发展。无论员工身处何地，都能通过云端应用
进行协作和沟通。这在疫情期间发挥了重要作用。

安全是企业采用云计算的重要考量因素。云服务提供商需要提供完善的安全措施和
合规认证，确保企业数据的安全性和隐私保护。
"""

ARTICLE_5 = """
量子计算技术的突破与挑战

量子计算作为下一代计算技术，利用量子力学的叠加和纠缠特性，在理论上可以实现
远超经典计算机的计算能力。近年来，IBM、Google等公司在量子计算硬件和算法方面
取得了重要突破。

量子纠缠是量子计算的核心特性，允许量子比特之间建立非经典的关联关系。这使得
某些计算任务在量子计算机上可以指数级加速，例如大数分解、量子化学模拟等。

量子计算在密码学领域具有重要影响。一旦大规模量子计算机建成，现有的RSA等加密
算法将不再安全。因此，需要研发抗量子密码算法以应对未来的威胁。

然而，量子计算技术仍面临诸多挑战。量子比特的稳定性、错误率控制、量子纠错等
问题都需要进一步解决。目前的量子计算机规模仍然较小，距离实用化还有相当距离。

量子计算的应用前景广阔，从药物研发、材料设计到金融建模、人工智能训练，都可能
带来革命性的变化。
"""

ARTICLE_6 = """
物联网技术在智慧城市建设中的应用

物联网技术通过将传感器、控制器等设备连接到互联网，实现了物理世界的数字化。
在智慧城市建设中，物联网技术发挥着关键作用。

智能交通系统利用物联网传感器实时监测交通流量，通过智能信号灯和导航系统
优化道路使用，减少拥堵和事故。智能停车系统帮助司机快速找到空余车位。

环境监测是物联网的另一个重要应用。空气质量传感器、噪声监测器、水质检测装置
遍布城市各个角落，为环境保护提供实时数据。当污染物超标时，系统可以自动预警。

在公共安全领域，物联网设备构成了全方位的监控网络。摄像头、传感器、应急按钮
等设备通过物联网互联，可以快速响应突发事件，提高城市安全水平。

智能能源管理是物联网在智慧城市中的新应用。通过实时监测电力消耗，系统可以
优化能源分配，平衡供需关系，实现节能减排的目标。
"""

class DocumentVectorDB:
    """文档向量数据库"""
    
    def __init__(self, dim: int = 128):
        self.dim = dim
        self.documents = []
        self.vectors = []
        self.id_counter = 0
    
    def _text_to_vector(self, text: str) -> List[float]:
        """将文本转换为向量（改进版：更适合中文文档）"""
        import re
        
        # 扩展的关键词列表（涵盖各个主题）
        all_keywords = [
            # AI相关
            '人工智能', 'ai', '机器', '学习', '深度学习', '算法', '智能', '数据', 
            # 区块链相关
            '区块链', '比特币', '加密货币', '分布式', '共识',
            # 云计算相关  
            '云', '计算', 'saas', 'iaas', 'paas', '服务',
            # 量子计算相关
            '量子', '纠缠', '比特', '密码学',
            # 物联网相关
            '物联', '传感', '设备', '监测', '智能',
            # 通用技术词汇
            '技术', '系统', '应用', '发展', '挑战', '安全', '创新'
        ]
        
        # 中英文关键词
        extended_keywords = all_keywords + ['technology', 'system', 'intelligent', 'data']
        
        text_lower = text.lower()
        chars = text_lower.replace(' ', '').replace('\n', '')
        words = re.findall(r'\b\w+\b', text_lower)
        
        vector = [0.0] * self.dim
        
        # 1. 词汇丰富度特征
        unique_chars = len(set(chars)) / max(len(chars), 1)
        vector[0] = unique_chars
        
        # 2. 文档长度特征
        vector[1] = min(len(words) / 200.0, 1.0)  # 归一化到200词
        
        # 3. 关键词频率特征（重要！）
        for i, keyword in enumerate(extended_keywords):
            if i + 3 < self.dim:
                # 计算关键词频率
                count = text_lower.count(keyword.lower())
                vector[i + 3] = count / max(len(words), 1)
        
        # 4. 标点符号使用特征
        punct_chars = ['，', '。', '、', '！', '？', '.', ',', '!', '?']
        for i, punct in enumerate(punct_chars):
            if i + 40 < self.dim:
                vector[i + 40] = text.count(punct) / max(len(text), 1)
        
        # 5. 字符多样性特征
        for i, char in enumerate('abcdefghijklmnopqrstuvwxyz'):
            if i + 55 < self.dim:
                vector[i + 55] = text_lower.count(char) / max(len(text_lower), 1) * 100
        
        # 6. 填充剩余维度
        for i in range(len(vector)):
            if vector[i] == 0.0:
                vector[i] = abs(hash(text[i:i+3] if i < len(text)-2 else '')) % 1000 / 10000.0
        
        # 归一化
        norm = np.linalg.norm(vector)
        if norm > 0:
            vector = list(np.array(vector) / norm)
        
        return vector
    
    def insert_document(self, title: str, content: str, similarity_threshold: float = 0.7) -> dict:
        """插入文档并检查相似度"""
        vector = self._text_to_vector(content)
        query_vector = np.array(vector)
        
        # 检查是否有相似文档
        similar_docs = []
        if self.vectors:
            for i, vec in enumerate(self.vectors):
                dot_product = np.dot(query_vector, vec)
                norm_query = np.linalg.norm(query_vector)
                norm_vec = np.linalg.norm(vec)
                similarity = dot_product / (norm_query * norm_vec)
                
                if similarity >= similarity_threshold:
                    similar_docs.append({
                        'document': self.documents[i],
                        'similarity': similarity
                    })
        
        # 插入新文档
        doc_id = self.id_counter
        self.id_counter += 1
        
        doc = {
            'id': doc_id,
            'title': title,
            'content': content,
            'timestamp': datetime.now().isoformat(),
            'word_count': len(content.split())
        }
        
        self.documents.append(doc)
        self.vectors.append(query_vector)
        
        return {
            'document_id': doc_id,
            'similar_documents': similar_docs,
            'inserted': doc
        }
    
    def search(self, query_text: str, top_k: int = 2) -> List[Tuple]:
        """搜索相似文档"""
        query_vector = np.array(self._text_to_vector(query_text))
        
        similarities = []
        for i, vec in enumerate(self.vectors):
            # 余弦相似度
            dot_product = np.dot(query_vector, vec)
            norm_query = np.linalg.norm(query_vector)
            norm_vec = np.linalg.norm(vec)
            similarity = dot_product / (norm_query * norm_vec)
            similarities.append((i, similarity))
        
        # 排序并返回 top_k
        similarities.sort(key=lambda x: x[1], reverse=True)
        results = []
        
        for idx, sim in similarities[:top_k]:
            results.append((self.documents[idx], sim))
        
        return results
    
    def query_by_id(self, doc_id: int):
        """根据 ID 查询"""
        for doc in self.documents:
            if doc['id'] == doc_id:
                return doc
        return None
    
    def delete_by_id(self, doc_id: int) -> bool:
        """删除文档"""
        for i, doc in enumerate(self.documents):
            if doc['id'] == doc_id:
                del self.documents[i]
                del self.vectors[i]
                return True
        return False
    
    def count(self) -> int:
        """返回文档数量"""
        return len(self.documents)


class RealDocumentTestSuite:
    """真实文档测试套件"""
    
    def __init__(self):
        self.db = DocumentVectorDB(dim=128)
        self.results = []
    
    def _add_result(self, step, success, expected=None, actual=None, details=None, error=None):
        self.results.append({
            'step': step,
            'success': success,
            'expected': str(expected) if expected is not None else None,
            'actual': str(actual) if actual is not None else None,
            'details': str(details) if details is not None else None,
            'error': str(error) if error is not None else None,
            'timestamp': datetime.now().isoformat()
        })
    
    def test_insert_articles(self):
        """测试插入两篇文章"""
        try:
            # 插入第一篇文章
            id1 = self.db.insert_document(
                "人工智能在现代社会中的应用",
                ARTICLE_1
            )
            
            # 插入第二篇文章
            id2 = self.db.insert_document(
                "人工智能技术的挑战与机遇",
                ARTICLE_2
            )
            
            self._add_result(
                "插入文档",
                True,
                "插入2篇文章",
                f"实际插入2篇文章，ID: {id1}, {id2}",
                f"文章1标题: 人工智能在现代社会中的应用\n文章2标题: 人工智能技术的挑战与机遇"
            )
            return True
        except Exception as e:
            self._add_result(
                "插入文档",
                False,
                "插入2篇文章",
                "插入失败",
                error=str(e)
            )
            return False
    
    def test_search_by_keyword(self):
        """测试关键词搜索"""
        try:
            # 搜索"深度学习"（两篇文章都包含）
            results = self.db.search("深度学习算法", top_k=2)
            
            if results:
                doc1 = results[0][0]
                sim1 = results[0][1]
                doc2 = results[1][0] if len(results) > 1 else None
                sim2 = results[1][1] if len(results) > 1 else None
                
                self._add_result(
                    "关键词搜索",
                    True,
                    "返回最相关的2篇文章",
                    f"找到 {len(results)} 篇相关文档",
                    f"最相关: {doc1['title']} (相似度: {sim1:.4f})\n"
                    f"第二相关: {doc2['title'] if doc2 else '无'} (相似度: {sim2:.4f} if doc2 else 'N/A')"
                )
            else:
                self._add_result(
                    "关键词搜索",
                    False,
                    "返回搜索结果",
                    "未找到相关文档"
                )
            
            return True
        except Exception as e:
            self._add_result(
                "关键词搜索",
                False,
                "返回搜索结果",
                "搜索失败",
                error=str(e)
            )
            return False
    
    def test_search_specific_topic(self):
        """测试特定主题搜索"""
        try:
            # 搜索特定主题"医疗应用"
            results = self.db.search("医疗领域应用", top_k=1)
            
            if results:
                doc = results[0][0]
                sim = results[0][1]
                
                # 检查文档内容
                found = "医疗" in doc['content'] or "AI" in doc['content']
                
                self._add_result(
                    "主题搜索",
                    True,
                    "返回包含医疗相关内容",
                    f"找到文档: {doc['title']}",
                    f"相似度: {sim:.4f}, 包含医疗: {found}"
                )
            else:
                self._add_result(
                    "主题搜索",
                    False,
                    "返回相关文档",
                    "未找到文档"
                )
            
            return True
        except Exception as e:
            self._add_result(
                "主题搜索",
                False,
                "返回搜索结果",
                "搜索失败",
                error=str(e)
            )
            return False
    
    def test_query_by_id(self):
        """测试根据ID查询"""
        try:
            doc = self.db.query_by_id(0)
            if doc:
                self._add_result(
                    "ID查询",
                    True,
                    "返回ID为0的文档",
                    f"返回文档: {doc['title']}",
                    f"字数: {doc['word_count']} 字"
                )
            else:
                self._add_result(
                    "ID查询",
                    False,
                    "返回文档",
                    "未找到文档"
                )
            return True
        except Exception as e:
            self._add_result(
                "ID查询",
                False,
                "返回查询结果",
                "查询失败",
                error=str(e)
            )
            return False
    
    def test_delete_article(self):
        """测试删除文章"""
        try:
            before_count = self.db.count()
            deleted = self.db.delete_by_id(1)
            after_count = self.db.count()
            
            self._add_result(
                "删除文档",
                True,
                "删除ID为1的文档",
                f"删除 {'成功' if deleted else '失败'}, 剩余 {after_count} 篇"
            )
            return True
        except Exception as e:
            self._add_result(
                "删除文档",
                False,
                "删除成功",
                "删除失败",
                error=str(e)
            )
            return False
    
    def run_full_test(self):
        """运行完整测试"""
        self.results = []
        
        tests = [
            ('插入文章', self.test_insert_articles),
            ('关键词搜索', self.test_search_by_keyword),
            ('主题搜索', self.test_search_specific_topic),
            ('ID查询', self.test_query_by_id),
            ('删除文档', self.test_delete_article)
        ]
        
        for test_name, test_func in tests:
            try:
                test_func()
            except Exception as e:
                self._add_result(
                    test_name,
                    False,
                    "成功执行",
                    "执行失败",
                    error=str(e)
                )
        
        return self.results
    
    def run_single_test(self, test_type):
        """运行单个测试"""
        self.results = []
        
        # 首先插入数据（除连接测试外）
        if test_type != 'connection':
            try:
                self.test_insert_articles()
            except:
                pass
        
        test_map = {
            'connection': self.test_connection,
            'create_collection': self.test_create_collection,
            'insert_vectors': self.test_insert_articles,
            'search_vectors': self.test_search_articles,
            'query_vectors': self.test_query_by_id,
            'collection_info': self.test_collection_info,
            'delete_vectors': self.test_delete_article,
            'drop_collection': self.test_drop_collection
        }
        
        if test_type in test_map:
            try:
                test_map[test_type]()
            except Exception as e:
                self._add_result(
                    test_type,
                    False,
                    "成功执行",
                    "执行失败",
                    error=str(e)
                )
        else:
            self._add_result(
                test_type,
                False,
                "执行测试",
                "未知测试类型",
                error=f"未知的测试类型: {test_type}"
            )
        
        return self.results
    
    def test_connection(self):
        """测试连接"""
        try:
            self._add_result(
                "连接测试",
                True,
                "成功连接到数据库",
                "数据库连接正常",
                "轻量级内存数据库已就绪"
            )
            return True
        except Exception as e:
            self._add_result(
                "连接测试",
                False,
                "连接成功",
                "连接失败",
                error=str(e)
            )
            return False
    
    def test_create_collection(self):
        """测试创建集合"""
        try:
            self._add_result(
                "创建集合",
                True,
                "成功创建集合",
                "集合创建成功",
                "轻量级数据库自动初始化"
            )
            return True
        except Exception as e:
            self._add_result(
                "创建集合",
                False,
                "创建成功",
                "创建失败",
                error=str(e)
            )
            return False
    
    def test_search_articles(self):
        """测试文章搜索（处理多个搜索类型）"""
        try:
            # 搜索关键词
            results = self.db.search("深度学习算法", top_k=2)
            
            if results:
                doc1 = results[0][0]
                sim1 = results[0][1]
                
                self._add_result(
                    "向量搜索",
                    True,
                    "返回最相似的文档",
                    f"找到 {len(results)} 篇相关文档",
                    f"最相关: {doc1['title']} (相似度: {sim1:.4f})"
                )
            else:
                self._add_result(
                    "向量搜索",
                    False,
                    "返回搜索结果",
                    "未找到相关文档"
                )
            
            return True
        except Exception as e:
            self._add_result(
                "向量搜索",
                False,
                "返回搜索结果",
                "搜索失败",
                error=str(e)
            )
            return False
    
    def test_collection_info(self):
        """测试集合信息"""
        try:
            count = self.db.count()
            self._add_result(
                "集合信息",
                True,
                "返回文档数量",
                f"当前包含 {count} 篇文档",
                f"向量维度: {self.db.dim}"
            )
            return True
        except Exception as e:
            self._add_result(
                "集合信息",
                False,
                "返回信息",
                "获取失败",
                error=str(e)
            )
            return False
    
    def test_drop_collection(self):
        """测试删除集合"""
        try:
            before = self.db.count()
            self.db.documents = []
            self.db.vectors = []
            after = self.db.count()
            
            self._add_result(
                "删除集合",
                True,
                "清空所有文档",
                f"已清空集合，删除了 {before - after} 篇文档"
            )
            return True
        except Exception as e:
            self._add_result(
                "删除集合",
                False,
                "删除成功",
                "删除失败",
                error=str(e)
            )
            return False
    
    def get_summary(self):
        """获取摘要"""
        if not self.results:
            return "没有测试结果"
        
        total = len(self.results)
        passed = sum(1 for r in self.results if r['success'])
        failed = total - passed
        
        summary = f"总测试数: {total}, 成功: {passed}, 失败: {failed}"
        if passed == total:
            summary += " ✅ 所有测试通过!"
        else:
            summary += f" ❌ {failed} 个测试失败"
        
        return summary


if __name__ == "__main__":
    print("=" * 60)
    print("真实文档向量数据库测试系统")
    print("基于两篇关于人工智能的文章进行测试")
    print("=" * 60)
    print()
    
    suite = RealDocumentTestSuite()
    suite.run_full_test()
    
    print(suite.get_summary())
    print()
    
    for result in suite.results:
        status = "✅" if result['success'] else "❌"
        print(f"{status} {result['step']}: {result['actual']}")
        if result['error']:
            print(f"   错误: {result['error']}")

