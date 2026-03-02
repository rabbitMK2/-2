"""
视频分析模块
实现真实的视频内容分析
"""
import cv2
import numpy as np
from PIL import Image
import io
import base64
from typing import Dict, Any, List, Tuple
import tempfile
import os

class VideoAnalyzer:
    """视频分析器"""
    
    def __init__(self):
        self.supported_formats = ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm']
    
    def extract_frames(self, video_path: str, num_frames: int = 10) -> List[np.ndarray]:
        """提取视频关键帧"""
        try:
            cap = cv2.VideoCapture(video_path)
            if not cap.isOpened():
                return []
            
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            fps = cap.get(cv2.CAP_PROP_FPS)
            duration = total_frames / fps if fps > 0 else 0
            
            # 计算采样间隔
            if total_frames <= num_frames:
                frame_indices = list(range(total_frames))
            else:
                step = total_frames // num_frames
                frame_indices = [i * step for i in range(num_frames)]
            
            frames = []
            for frame_idx in frame_indices:
                cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
                ret, frame = cap.read()
                if ret:
                    frames.append(frame)
            
            cap.release()
            return frames
            
        except Exception as e:
            print(f"提取帧时出错: {e}")
            return []
    
    def analyze_frames(self, frames: List[np.ndarray]) -> Dict[str, Any]:
        """分析视频帧内容"""
        if not frames:
            return {"error": "没有可分析的帧"}
        
        analysis = {
            "total_frames": len(frames),
            "frame_analysis": [],
            "dominant_colors": [],
            "brightness_levels": [],
            "motion_analysis": [],
            "text_detection": [],
            "scene_changes": []
        }
        
        for i, frame in enumerate(frames):
            frame_info = {
                "frame_index": i,
                "brightness": self.calculate_brightness(frame),
                "dominant_color": self.get_dominant_color(frame),
                "edges": self.detect_edges(frame),
                "text_regions": self.detect_text_regions(frame)
            }
            analysis["frame_analysis"].append(frame_info)
            analysis["brightness_levels"].append(frame_info["brightness"])
            analysis["dominant_colors"].append(frame_info["dominant_color"])
        
        # 分析整体特征
        analysis["average_brightness"] = np.mean(analysis["brightness_levels"])
        analysis["brightness_variance"] = np.var(analysis["brightness_levels"])
        analysis["color_diversity"] = len(set(analysis["dominant_colors"]))
        
        return analysis
    
    def calculate_brightness(self, frame: np.ndarray) -> float:
        """计算帧的亮度"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return np.mean(gray)
    
    def get_dominant_color(self, frame: np.ndarray) -> str:
        """获取帧的主要颜色"""
        try:
            # 将帧转换为RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # 重塑像素数组
            pixels = rgb_frame.reshape(-1, 3)
            
            # 使用K-means聚类找到主要颜色
            from sklearn.cluster import KMeans
            kmeans = KMeans(n_clusters=1, random_state=42)
            kmeans.fit(pixels)
            
            dominant_color = kmeans.cluster_centers_[0]
            return f"RGB({int(dominant_color[0])}, {int(dominant_color[1])}, {int(dominant_color[2])})"
        except:
            return "RGB(128, 128, 128)"  # 默认灰色
    
    def detect_edges(self, frame: np.ndarray) -> int:
        """检测边缘数量"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        return np.sum(edges > 0)
    
    def detect_text_regions(self, frame: np.ndarray) -> List[Dict]:
        """检测文本区域（简化版）"""
        # 这里可以实现OCR文本检测
        # 由于需要额外的依赖，这里返回空列表
        return []
    
    def analyze_video_content(self, video_path: str) -> Dict[str, Any]:
        """分析视频内容"""
        try:
            # 获取视频基本信息
            cap = cv2.VideoCapture(video_path)
            if not cap.isOpened():
                return {"error": "无法打开视频文件"}
            
            fps = cap.get(cv2.CAP_PROP_FPS)
            frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            duration = frame_count / fps if fps > 0 else 0
            
            cap.release()
            
            # 提取关键帧
            frames = self.extract_frames(video_path, 10)
            
            # 分析帧内容
            frame_analysis = self.analyze_frames(frames)
            
            # 生成分析报告
            analysis_report = {
                "video_info": {
                    "duration": duration,
                    "fps": fps,
                    "resolution": f"{width}x{height}",
                    "frame_count": frame_count
                },
                "content_analysis": frame_analysis,
                "summary": self.generate_video_summary(video_path, frame_analysis),
                "key_features": self.extract_key_features(frame_analysis)
            }
            
            return analysis_report
            
        except Exception as e:
            return {"error": f"视频分析失败: {str(e)}"}
    
    def generate_video_summary(self, video_path: str, frame_analysis: Dict) -> str:
        """生成视频摘要"""
        if "error" in frame_analysis:
            return f"视频分析失败: {frame_analysis['error']}"
        
        duration = frame_analysis.get("total_frames", 0)
        avg_brightness = frame_analysis.get("average_brightness", 0)
        color_diversity = frame_analysis.get("color_diversity", 0)
        
        summary = f"""
视频分析摘要：
- 总帧数: {duration}
- 平均亮度: {avg_brightness:.2f}
- 颜色多样性: {color_diversity}种主要颜色
- 视频质量: {'高' if avg_brightness > 100 else '中等' if avg_brightness > 50 else '较低'}
        """.strip()
        
        return summary
    
    def extract_key_features(self, frame_analysis: Dict) -> List[str]:
        """提取关键特征"""
        features = []
        
        if frame_analysis.get("average_brightness", 0) > 100:
            features.append("高亮度视频")
        elif frame_analysis.get("average_brightness", 0) < 50:
            features.append("低亮度视频")
        
        if frame_analysis.get("color_diversity", 0) > 5:
            features.append("色彩丰富")
        else:
            features.append("色彩单一")
        
        if frame_analysis.get("brightness_variance", 0) > 1000:
            features.append("亮度变化较大")
        else:
            features.append("亮度稳定")
        
        return features

# 创建全局实例
video_analyzer = VideoAnalyzer()
