#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
无需 Docker 的轻量级向量数据库测试系统
使用 NumPy 实现基本的向量相似度搜索功能
"""

import numpy as np
from typing import List, Tuple
import random
from datetime import datetime

class SimpleVectorDB:
    """简单的内存向量数据库"""
    
    def __init__(self, dim: int = 128):
        self.dim = dim
        self.vectors = []
        self.metadata = []
        self.id_counter = 0
    
    def insert(self, vectors: List[List[float]], texts: List[str] = None) -> List[int]:
        """插入向量"""
        ids = []
        for i, vector in enumerate(vectors):
            if len(vector) != self.dim:
                raise ValueError(f"向量维度必须是 {self.dim}")
            
            self.vectors.append(np.array(vector))
            self.metadata.append({
                'id': self.id_counter,
                'text': texts[i] if texts else f'文本 {self.id_counter}',
                'timestamp': datetime.now().isoformat()
            })
            ids.append(self.id_counter)
            self.id_counter += 1
        
        return ids
    
    def search(self, query_vector: List[float], top_k: int = 5) -> List[Tuple]:
        """向量搜索"""
        query = np.array(query_vector)
        if len(query) != self.dim:
            raise ValueError(f"查询向量维度必须是 {self.dim}")
        
        # 计算所有向量的余弦相似度
        similarities = []
        for i, vec in enumerate(self.vectors):
            # 余弦相似度
            dot_product = np.dot(query, vec)
            norm_query = np.linalg.norm(query)
            norm_vec = np.linalg.norm(vec)
            similarity = dot_product / (norm_query * norm_vec)
            similarities.append((i, similarity))
        
        # 排序并返回 top_k
        similarities.sort(key=lambda x: x[1], reverse=True)
        results = []
        
        for idx, sim in similarities[:top_k]:
            results.append((self.metadata[idx], sim))
        
        return results
    
    def query(self, ids: List[int]) -> List[dict]:
        """根据 ID 查询"""
        results = []
        for vec_id in ids:
            for meta in self.metadata:
                if meta['id'] == vec_id:
                    results.append(meta)
                    break
        return results
    
    def delete(self, ids: List[int]) -> int:
        """删除向量"""
        deleted = 0
        for vec_id in ids:
            for i, meta in enumerate(self.metadata):
                if meta['id'] == vec_id:
                    del self.vectors[i]
                    del self.metadata[i]
                    deleted += 1
                    break
        return deleted
    
    def count(self) -> int:
        """返回向量数量"""
        return len(self.vectors)
    
    def clear(self):
        """清空所有数据"""
        self.vectors = []
        self.metadata = []
        self.id_counter = 0


class LightweightTestSuite:
    """轻量级测试套件"""
    
    def __init__(self):
        self.db = SimpleVectorDB(dim=128)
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
    
    def test_insert(self):
        """测试插入向量"""
        try:
            vectors = [[random.random() for _ in range(128)] for _ in range(100)]
            texts = [f"测试文本 {i}" for i in range(100)]
            
            ids = self.db.insert(vectors, texts)
            
            self._add_result(
                "插入向量数据",
                True,
                "插入100条记录",
                f"实际插入 {len(ids)} 条记录",
                f"前5个ID: {ids[:5]}"
            )
            return True
        except Exception as e:
            self._add_result(
                "插入向量数据",
                False,
                "插入成功",
                "插入失败",
                error=str(e)
            )
            return False
    
    def test_search(self):
        """测试向量搜索"""
        try:
            query_vector = [random.random() for _ in range(128)]
            results = self.db.search(query_vector, top_k=5)
            
            self._add_result(
                "向量搜索",
                True,
                "返回5条最相似结果",
                f"实际返回 {len(results)} 条结果",
                f"最高相似度: {results[0][1]:.4f}, ID: {results[0][0]['id']}"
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
    
    def test_query(self):
        """测试查询"""
        try:
            results = self.db.query([0, 1, 2])
            self._add_result(
                "查询向量",
                True,
                "返回3条记录",
                f"实际返回 {len(results)} 条记录"
            )
            return True
        except Exception as e:
            self._add_result(
                "查询向量",
                False,
                "返回查询结果",
                "查询失败",
                error=str(e)
            )
            return False
    
    def test_delete(self):
        """测试删除"""
        try:
            before_count = self.db.count()
            deleted = self.db.delete([0, 1, 2])
            after_count = self.db.count()
            
            self._add_result(
                "删除向量",
                True,
                "删除3条记录",
                f"实际删除 {deleted} 条，剩余 {after_count} 条"
            )
            return True
        except Exception as e:
            self._add_result(
                "删除向量",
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
            ('插入向量', self.test_insert),
            ('向量搜索', self.test_search),
            ('查询向量', self.test_query),
            ('删除向量', self.test_delete)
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
        
        test_map = {
            'insert_vectors': self.test_insert,
            'search_vectors': self.test_search,
            'query_vectors': self.test_query,
            'delete_vectors': self.test_delete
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
    print("轻量级向量数据库测试系统")
    print("无需 Docker，使用纯 Python 实现")
    print("=" * 60)
    print()
    
    suite = LightweightTestSuite()
    suite.run_full_test()
    
    print(suite.get_summary())
    print()
    
    for result in suite.results:
        status = "✅" if result['success'] else "❌"
        print(f"{status} {result['step']}: {result['actual']}")
        if result['error']:
            print(f"   错误: {result['error']}")

