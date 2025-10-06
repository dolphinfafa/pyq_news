"""
数据管理模块
负责数据的读取、保存、查询和统计
"""

import json
import pandas as pd
from pathlib import Path
from typing import List, Dict
from datetime import datetime
from loguru import logger


class MomentsDataManager:
    """朋友圈数据管理器"""
    
    def __init__(self, data_dir: str = "moments_data"):
        """
        初始化数据管理器
        
        Args:
            data_dir: 数据目录
        """
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
    
    def load_all_data(self) -> List[Dict]:
        """
        加载所有历史数据
        
        Returns:
            所有朋友圈数据列表
        """
        all_data = []
        
        for json_file in self.data_dir.glob("moments_*.json"):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    all_data.extend(data)
            except Exception as e:
                logger.error(f"读取文件 {json_file} 失败: {e}")
        
        logger.info(f"共加载 {len(all_data)} 条历史记录")
        return all_data
    
    def get_latest_data(self) -> List[Dict]:
        """
        获取最新的一次采集数据
        
        Returns:
            最新的朋友圈数据列表
        """
        json_files = list(self.data_dir.glob("moments_*.json"))
        
        if not json_files:
            logger.warning("没有找到任何数据文件")
            return []
        
        # 按修改时间排序，获取最新的文件
        latest_file = max(json_files, key=lambda x: x.stat().st_mtime)
        
        try:
            with open(latest_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            logger.info(f"加载最新数据文件: {latest_file}")
            return data
        except Exception as e:
            logger.error(f"读取最新数据失败: {e}")
            return []
    
    def search_by_author(self, author: str) -> List[Dict]:
        """
        按作者搜索朋友圈
        
        Args:
            author: 作者名称
            
        Returns:
            匹配的朋友圈列表
        """
        all_data = self.load_all_data()
        results = [item for item in all_data if author in item.get("author", "")]
        logger.info(f"找到 {len(results)} 条来自 {author} 的朋友圈")
        return results
    
    def search_by_keyword(self, keyword: str) -> List[Dict]:
        """
        按关键词搜索朋友圈内容
        
        Args:
            keyword: 搜索关键词
            
        Returns:
            匹配的朋友圈列表
        """
        all_data = self.load_all_data()
        results = [
            item for item in all_data 
            if keyword in item.get("content", "") or keyword in item.get("author", "")
        ]
        logger.info(f"找到 {len(results)} 条包含关键词 '{keyword}' 的朋友圈")
        return results
    
    def get_statistics(self) -> Dict:
        """
        获取数据统计信息
        
        Returns:
            统计信息字典
        """
        all_data = self.load_all_data()
        
        if not all_data:
            return {
                "total_moments": 0,
                "total_authors": 0,
                "data_files": 0
            }
        
        df = pd.DataFrame(all_data)
        
        stats = {
            "total_moments": len(all_data),
            "total_authors": df["author"].nunique() if "author" in df.columns else 0,
            "data_files": len(list(self.data_dir.glob("moments_*.json"))),
            "authors_list": df["author"].value_counts().to_dict() if "author" in df.columns else {}
        }
        
        return stats
    
    def export_to_excel(self, output_file: str = None):
        """
        导出所有数据到Excel
        
        Args:
            output_file: 输出文件路径，如果为None则自动生成
        """
        all_data = self.load_all_data()
        
        if not all_data:
            logger.warning("没有数据可导出")
            return
        
        if output_file is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = self.data_dir / f"moments_all_{timestamp}.xlsx"
        
        df = pd.DataFrame(all_data)
        
        try:
            df.to_excel(output_file, index=False, engine='openpyxl')
            logger.info(f"数据已导出到 Excel: {output_file}")
        except Exception as e:
            logger.error(f"导出Excel失败: {e}")
            logger.info("尝试导出为CSV格式...")
            csv_file = str(output_file).replace('.xlsx', '.csv')
            df.to_csv(csv_file, index=False, encoding='utf-8-sig')
            logger.info(f"数据已导出到 CSV: {csv_file}")
    
    def clean_duplicates(self):
        """清理重复数据并保存"""
        all_data = self.load_all_data()
        
        if not all_data:
            logger.warning("没有数据可清理")
            return
        
        # 简单去重：基于作者和内容
        unique_data = []
        seen = set()
        
        for item in all_data:
            key = (item.get("author", ""), item.get("content", ""))
            if key not in seen:
                seen.add(key)
                unique_data.append(item)
        
        removed_count = len(all_data) - len(unique_data)
        logger.info(f"去重完成，删除 {removed_count} 条重复记录")
        
        # 保存去重后的数据
        if removed_count > 0:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            clean_file = self.data_dir / f"moments_clean_{timestamp}.json"
            
            with open(clean_file, 'w', encoding='utf-8') as f:
                json.dump(unique_data, f, ensure_ascii=False, indent=2)
            
            logger.info(f"去重后的数据已保存到: {clean_file}")


def main():
    """示例：数据管理功能演示"""
    manager = MomentsDataManager()
    
    # 获取统计信息
    print("\n=== 数据统计 ===")
    stats = manager.get_statistics()
    print(f"总朋友圈数: {stats['total_moments']}")
    print(f"总作者数: {stats['total_authors']}")
    print(f"数据文件数: {stats['data_files']}")
    
    # 显示每个作者的朋友圈数量
    if stats.get('authors_list'):
        print("\n=== 作者排行 ===")
        for author, count in list(stats['authors_list'].items())[:10]:
            print(f"{author}: {count} 条")
    
    # 导出数据
    # manager.export_to_excel()


if __name__ == "__main__":
    main()

