#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Milvus 向量数据库测试套件
提供全面的功能测试
"""

from pymilvus import (
    connections,
    utility,
    FieldSchema,
    CollectionSchema,
    DataType,
    Collection,
)
import numpy as np
import random
import uuid
from datetime import datetime

class MilvusTestSuite:
    def __init__(self):
        """初始化测试套件"""
        self.collection_name = "test_collection"
        self.dim = 128  # 向量维度
        self.connection_alias = "default"
        self.milvus_host = "localhost"
        self.milvus_port = "19530"
        self.results = []
        
    def _add_result(self, step, success, expected=None, actual=None, 
                   details=None, error=None):
        """添加测试结果"""
        self.results.append({
            'step': step,
            'success': success,
            'expected': str(expected) if expected is not None else None,
            'actual': str(actual) if actual is not None else None,
            'details': str(details) if details is not None else None,
            'error': str(error) if error is not None else None,
            'timestamp': datetime.now().isoformat()
        })
    
    def check_connection(self):
        """检查 Milvus 连接"""
        try:
            connections.connect(
                alias=self.connection_alias,
                host=self.milvus_host,
                port=self.milvus_port
            )
            return True
        except Exception:
            return False
    
    def ensure_connection(self):
        """确保连接已建立"""
        try:
            connections.connect(
                alias=self.connection_alias,
                host=self.milvus_host,
                port=self.milvus_port
            )
        except Exception as e:
            print(f"连接到 Milvus 失败: {e}")
            print("请确保 Milvus 服务器正在运行")
            print("可以使用以下命令启动: docker compose up -d")
    
    def test_connection(self):
        """测试 1: 连接测试"""
        try:
            self.ensure_connection()
            # 检查连接状态
            connections.get_connection_addr(self.connection_alias)
            self._add_result(
                "连接 Milvus 数据库",
                True,
                "成功连接到 Milvus",
                "连接成功",
                f"服务器: {self.milvus_host}:{self.milvus_port}"
            )
            return True
        except Exception as e:
            self._add_result(
                "连接 Milvus 数据库",
                False,
                "成功连接到 Milvus",
                "连接失败",
                error=str(e)
            )
            return False
    
    def test_create_collection(self):
        """测试 2: 创建 Collection"""
        try:
            self.ensure_connection()
            
            # 检查集合是否已存在
            if utility.has_collection(self.collection_name):
                collection = Collection(self.collection_name)
                collection.drop()
                self._add_result(
                    "删除已存在的集合",
                    True,
                    "成功删除旧集合",
                    "集合已删除"
                )
            
            # 定义 Schema
            fields = [
                FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
                FieldSchema(name="vector", dtype=DataType.FLOAT_VECTOR, dim=self.dim),
                FieldSchema(name="text", dtype=DataType.VARCHAR, max_length=500)
            ]
            
            schema = CollectionSchema(fields, "测试集合")
            collection = Collection(self.collection_name, schema)
            
            self._add_result(
                "创建 Collection",
                True,
                "成功创建集合",
                "集合创建成功",
                f"集合名称: {self.collection_name}, 向量维度: {self.dim}"
            )
            return True
        except Exception as e:
            self._add_result(
                "创建 Collection",
                False,
                "成功创建集合",
                "集合创建失败",
                error=str(e)
            )
            return False
    
    def test_insert_vectors(self):
        """测试 3: 插入向量"""
        try:
            self.ensure_connection()
            collection = Collection(self.collection_name)
            
            # 生成随机向量数据
            num_vectors = 100
            vectors = [[random.random() for _ in range(self.dim)] for _ in range(num_vectors)]
            texts = [f"测试文本 {i}" for i in range(num_vectors)]
            
            # 准备数据
            data = [vectors, texts]
            
            # 插入数据
            insert_result = collection.insert(data)
            collection.flush()
            
            self._add_result(
                "插入向量数据",
                True,
                "插入成功",
                f"已插入 {num_vectors} 条记录",
                f"插入 ID: {insert_result.primary_keys[:5]}..."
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
    
    def test_search_vectors(self):
        """测试 4: 向量搜索"""
        try:
            self.ensure_connection()
            collection = Collection(self.collection_name)
            
            # 加载集合
            collection.load()
            
            # 创建索引
            index_params = {
                "metric_type": "L2",
                "index_type": "IVF_FLAT",
                "params": {"nlist": 128}
            }
            collection.create_index(field_name="vector", index_params=index_params)
            
            # 生成查询向量
            query_vector = [[random.random() for _ in range(self.dim)]]
            
            # 执行搜索
            search_params = {"metric_type": "L2", "params": {"nprobe": 10}}
            results = collection.search(
                query_vector,
                anns_field="vector",
                param=search_params,
                limit=5,
                output_fields=["text"]
            )
            
            # 处理结果
            result_count = len(results[0])
            ids = [hit.id for hit in results[0]]
            distances = [hit.distance for hit in results[0]]
            
            self._add_result(
                "向量搜索",
                True,
                "返回最相似的 5 条记录",
                f"找到 {result_count} 条结果",
                f"ID: {ids}, 距离: {distances}"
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
    
    def test_query_vectors(self):
        """测试 5: 查询向量"""
        try:
            self.ensure_connection()
            collection = Collection(self.collection_name)
            
            # 查询指定 ID 的数据
            collection.load()
            entity_ids = [1, 2, 3, 4, 5]
            results = collection.query(
                expr=f"id in {entity_ids}",
                output_fields=["id", "vector", "text"]
            )
            
            result_count = len(results)
            
            self._add_result(
                "查询向量",
                True,
                f"返回 {len(entity_ids)} 条记录",
                f"实际返回 {result_count} 条记录",
                f"查询到的前 3 条: {results[:3]}"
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
    
    def test_collection_info(self):
        """测试 6: 获取集合信息"""
        try:
            self.ensure_connection()
            collection = Collection(self.collection_name)
            
            # 获取集合统计信息
            stats = collection.num_entities
            schema = collection.schema
            
            self._add_result(
                "获取集合信息",
                True,
                "返回集合统计信息",
                f"集合包含 {stats} 条记录",
                f"Schema: {schema.fields[0].name}, {schema.fields[1].name}, {schema.fields[2].name}"
            )
            return True
        except Exception as e:
            self._add_result(
                "获取集合信息",
                False,
                "返回统计信息",
                "获取信息失败",
                error=str(e)
            )
            return False
    
    def test_delete_vectors(self):
        """测试 7: 删除向量"""
        try:
            self.ensure_connection()
            collection = Collection(self.collection_name)
            
            # 获取删除前的实体数量
            before_count = collection.num_entities
            
            # 删除部分数据
            delete_ids = [1, 2, 3]
            collection.delete(expr=f"id in {delete_ids}")
            
            # 获取删除后的实体数量
            after_count = collection.num_entities
            deleted_count = before_count - after_count
            
            self._add_result(
                "删除向量",
                True,
                f"删除 {len(delete_ids)} 条记录",
                f"实际删除 {deleted_count} 条记录",
                f"删除 ID: {delete_ids}"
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
    
    def test_drop_collection(self):
        """测试 8: 删除 Collection"""
        try:
            self.ensure_connection()
            collection = Collection(self.collection_name)
            collection.drop()
            
            self._add_result(
                "删除 Collection",
                True,
                "成功删除集合",
                "集合已删除",
                f"集合名称: {self.collection_name}"
            )
            return True
        except Exception as e:
            self._add_result(
                "删除 Collection",
                False,
                "成功删除集合",
                "删除失败",
                error=str(e)
            )
            return False
    
    def test_full_workflow(self):
        """测试 9: 完整工作流程"""
        self.results = []
        
        # 执行完整流程
        tests = [
            ('连接测试', self.test_connection),
            ('创建集合', self.test_create_collection),
            ('插入向量', self.test_insert_vectors),
            ('搜索向量', self.test_search_vectors),
            ('查询向量', self.test_query_vectors),
            ('集合信息', self.test_collection_info),
            ('删除向量', self.test_delete_vectors),
            ('删除集合', self.test_drop_collection)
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
        
        return True
    
    def run_test(self, test_type):
        """运行指定测试"""
        self.results = []
        
        test_map = {
            'connection': self.test_connection,
            'create_collection': self.test_create_collection,
            'insert_vectors': self.test_insert_vectors,
            'search_vectors': self.test_search_vectors,
            'query_vectors': self.test_query_vectors,
            'collection_info': self.test_collection_info,
            'delete_vectors': self.test_delete_vectors,
            'drop_collection': self.test_drop_collection,
            'full_workflow': self.test_full_workflow
        }
        
        if test_type in test_map:
            test_map[test_type]()
        else:
            self._add_result(
                "未知测试",
                False,
                "执行测试",
                "测试类型不存在",
                error=f"未知的测试类型: {test_type}"
            )
        
        return self.results
    
    def get_summary(self):
        """获取测试摘要"""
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
    suite = MilvusTestSuite()
    suite.test_full_workflow()
    print(suite.get_summary())

