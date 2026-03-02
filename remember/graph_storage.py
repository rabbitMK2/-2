import networkx as nx
import json
import uuid
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional, Tuple
import threading
import time
import os
from config import *

class GraphStorage:
    def __init__(self):
        self.graph = nx.DiGraph()
        self.long_term_storage = nx.DiGraph()
        self.temp_storage = nx.DiGraph()
        self.lock = threading.Lock()
        self.running = True
        
        # 启动后台任务
        self.background_thread = threading.Thread(target=self._background_task, daemon=True)
        self.background_thread.start()
    
    def add_memory(self, content: str, keywords: List[str], image_urls: List[str] = None, 
                   is_long_term: bool = False, session_id: str = None) -> str:
        """添加记忆到存储系统"""
        memory_id = str(uuid.uuid4())
        current_time = datetime.now()
        
        # 创建记忆节点
        memory_data = {
            'id': memory_id,
            'content': content,
            'keywords': keywords,
            'image_urls': image_urls or [],
            'created_at': current_time.isoformat(),
            'session_id': session_id,
            'is_long_term': is_long_term,
            'reference_count': 0,
            'last_referenced': current_time.isoformat()
        }
        
        with self.lock:
            if is_long_term or LONG_TERM_MEMORY_TAG in keywords:
                # 直接存储到长期存储
                self.long_term_storage.add_node(memory_id, **memory_data)
                # 添加关键词边
                for keyword in keywords:
                    self.long_term_storage.add_edge(memory_id, f"keyword_{keyword}", 
                                                  relation="has_keyword")
            else:
                # 存储到临时存储
                self.temp_storage.add_node(memory_id, **memory_data)
                # 添加关键词边
                for keyword in keywords:
                    self.temp_storage.add_edge(memory_id, f"keyword_{keyword}", 
                                             relation="has_keyword")
        
        return memory_id
    
    def search_memories(self, query_keywords: List[str]) -> List[Dict[str, Any]]:
        """基于关键词搜索记忆"""
        results = []
        
        with self.lock:
            # 搜索长期存储
            long_term_results = self._search_in_graph(self.long_term_storage, query_keywords)
            # 搜索临时存储
            temp_results = self._search_in_graph(self.temp_storage, query_keywords)
            
            # 合并结果
            all_results = long_term_results + temp_results
            
            # 按相关性排序
            all_results.sort(key=lambda x: x['relevance_score'], reverse=True)
            
            # 过滤低相关性结果
            min_relevance = len(query_keywords) * MIN_RELEVANCE_THRESHOLD
            results = [r for r in all_results if r['relevance_score'] >= min_relevance]
        
        return results

    def get_memories_by_ids(self, ids: List[str]) -> List[Dict[str, Any]]:
        """根据ID列表获取记忆详情（长期与临时均查找）"""
        results: List[Dict[str, Any]] = []
        id_set = set(ids or [])
        with self.lock:
            # 长期
            for node_id in self.long_term_storage.nodes():
                if node_id in id_set and 'content' in self.long_term_storage.nodes[node_id]:
                    memory_data = self.long_term_storage.nodes[node_id]
                    results.append({
                        'id': memory_data['id'],
                        'content': memory_data['content'],
                        'keywords': memory_data.get('keywords', []),
                        'image_urls': memory_data.get('image_urls', []),
                        'created_at': memory_data.get('created_at'),
                        'relevance_score': 0,
                        'is_long_term': True
                    })
            # 临时
            for node_id in self.temp_storage.nodes():
                if node_id in id_set and 'content' in self.temp_storage.nodes[node_id]:
                    memory_data = self.temp_storage.nodes[node_id]
                    results.append({
                        'id': memory_data['id'],
                        'content': memory_data['content'],
                        'keywords': memory_data.get('keywords', []),
                        'image_urls': memory_data.get('image_urls', []),
                        'created_at': memory_data.get('created_at'),
                        'relevance_score': 0,
                        'is_long_term': memory_data.get('is_long_term', False)
                    })
        return results

    def delete_memory(self, memory_id: str) -> bool:
        """删除指定记忆（长期或临时）"""
        with self.lock:
            if memory_id in self.long_term_storage.nodes():
                self.long_term_storage.remove_node(memory_id)
                return True
            if memory_id in self.temp_storage.nodes():
                self.temp_storage.remove_node(memory_id)
                return True
        return False
    
    def _search_in_graph(self, graph: nx.DiGraph, query_keywords: List[str]) -> List[Dict[str, Any]]:
        """在指定图中搜索"""
        results = []
        
        for node_id in graph.nodes():
            if 'content' in graph.nodes[node_id]:  # 确保是记忆节点
                memory_data = graph.nodes[node_id]
                memory_keywords = memory_data.get('keywords', [])
                
                # 计算关键词重合度
                common_keywords = set(query_keywords) & set(memory_keywords)
                relevance_score = len(common_keywords)
                
                if relevance_score > 0:
                    result = {
                        'id': memory_data['id'],
                        'content': memory_data['content'],
                        'keywords': memory_data['keywords'],
                        'image_urls': memory_data.get('image_urls', []),
                        'created_at': memory_data['created_at'],
                        'relevance_score': relevance_score,
                        'is_long_term': memory_data.get('is_long_term', False)
                    }
                    results.append(result)
        
        return results
    
    def reference_memory(self, memory_id: str) -> bool:
        """引用记忆，增加引用次数"""
        with self.lock:
            # 在长期存储中查找
            if memory_id in self.long_term_storage.nodes():
                memory_data = self.long_term_storage.nodes[memory_id]
                memory_data['reference_count'] += 1
                memory_data['last_referenced'] = datetime.now().isoformat()
                return True
            
            # 在临时存储中查找
            if memory_id in self.temp_storage.nodes():
                memory_data = self.temp_storage.nodes[memory_id]
                memory_data['reference_count'] += 1
                memory_data['last_referenced'] = datetime.now().isoformat()
                return True
        
        return False
    
    def _background_task(self):
        """后台任务：处理临时存储的转移和清理"""
        while self.running:
            try:
                self._process_temp_storage()
                time.sleep(60)  # 每分钟检查一次
            except Exception as e:
                print(f"Background task error: {e}")
                time.sleep(60)
    
    def _process_temp_storage(self):
        """处理临时存储：转移符合条件的记忆到长期存储，删除过期记忆"""
        current_time = datetime.now()
        memories_to_move = []
        memories_to_remove = []
        
        with self.lock:
            for node_id in list(self.temp_storage.nodes()):
                if 'content' not in self.temp_storage.nodes[node_id]:
                    continue
                
                memory_data = self.temp_storage.nodes[node_id]
                created_at = datetime.fromisoformat(memory_data['created_at'])
                reference_count = memory_data.get('reference_count', 0)
                
                # 检查是否需要转移到长期存储
                should_move = (
                    LONG_TERM_MEMORY_TAG in memory_data.get('keywords', []) or
                    memory_data.get('is_long_term', False) or
                    (current_time - created_at).days <= TEMP_STORAGE_EXPIRY_DAYS and 
                    reference_count >= TEMP_STORAGE_REFERENCE_THRESHOLD
                )
                
                if should_move:
                    memories_to_move.append(node_id)
                elif (current_time - created_at).days > TEMP_STORAGE_EXPIRY_DAYS:
                    memories_to_remove.append(node_id)
            
            # 转移记忆到长期存储
            for node_id in memories_to_move:
                memory_data = self.temp_storage.nodes[node_id].copy()
                memory_data['is_long_term'] = True
                memory_data['moved_at'] = current_time.isoformat()
                
                # 添加到长期存储
                self.long_term_storage.add_node(node_id, **memory_data)
                
                # 复制关键词边
                for neighbor in self.temp_storage.neighbors(node_id):
                    if self.temp_storage[node_id][neighbor].get('relation') == 'has_keyword':
                        self.long_term_storage.add_edge(node_id, neighbor, 
                                                      relation="has_keyword")
                
                # 从临时存储中删除
                self.temp_storage.remove_node(node_id)
            
            # 删除过期记忆
            for node_id in memories_to_remove:
                self.temp_storage.remove_node(node_id)
    
    def get_memory_stats(self) -> Dict[str, Any]:
        """获取存储统计信息"""
        with self.lock:
            return {
                'long_term_count': len(self.long_term_storage.nodes()),
                'temp_count': len(self.temp_storage.nodes()),
                'total_keywords': len(set([n for n in self.long_term_storage.nodes() 
                                         if n.startswith('keyword_')]) | 
                                    set([n for n in self.temp_storage.nodes() 
                                        if n.startswith('keyword_')]))
            }
    
    def stop(self):
        """停止后台任务"""
        self.running = False
        if self.background_thread.is_alive():
            self.background_thread.join()
    
    def save_to_file(self, filename: str):
        """保存图数据到文件"""
        with self.lock:
            data = {
                'long_term_storage': nx.node_link_data(self.long_term_storage),
                'temp_storage': nx.node_link_data(self.temp_storage)
            }
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
    
    def load_from_file(self, filename: str):
        """从文件加载图数据"""
        if not os.path.exists(filename):
            return
        
        with self.lock:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.long_term_storage = nx.node_link_graph(data['long_term_storage'])
            self.temp_storage = nx.node_link_graph(data['temp_storage'])

