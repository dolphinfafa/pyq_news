"""
微信朋友圈自动化记录工具
自动打开微信朋友圈，提取内容并保存到本地
"""

import time
import json
import os
from datetime import datetime
from typing import List, Dict
import uiautomation as auto
from loguru import logger
import pandas as pd
from pathlib import Path


class WeChatMomentsScraper:
    """微信朋友圈自动化采集器"""
    
    def __init__(self, save_dir: str = "moments_data"):
        """
        初始化采集器
        
        Args:
            save_dir: 数据保存目录
        """
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(exist_ok=True)
        
        # 配置日志
        logger.add(
            self.save_dir / "scraper.log",
            rotation="1 day",
            retention="7 days",
            level="INFO"
        )
        
        self.wechat_window = None
        self.moments_data = []
        
    def find_wechat_window(self) -> bool:
        """
        查找并激活微信窗口
        
        Returns:
            是否成功找到微信窗口
        """
        try:
            logger.info("正在查找微信窗口...")
            
            # 尝试多种方法查找微信窗口
            # 方法1: 通过标准类名查找
            class_names = [
                "WeChatMainWndForPC",
                "WeChatLoginWndForPC",
                "Chrome_WidgetWin_1",
                "WeChatWindow"
            ]
            
            for class_name in class_names:
                logger.info(f"尝试通过类名查找: {class_name}")
                try:
                    window = auto.WindowControl(
                        searchDepth=1,
                        ClassName=class_name
                    )
                    
                    if window.Exists(0, 0):
                        self.wechat_window = window
                        logger.info(f"通过类名 {class_name} 找到微信窗口")
                        break
                except:
                    continue
            
            # 方法2: 如果上面的方法都失败，尝试通过窗口标题查找
            if self.wechat_window is None:
                logger.info("尝试通过窗口标题查找...")
                try:
                    # 查找标题包含"微信"的窗口
                    window = auto.WindowControl(
                        searchDepth=1,
                        Name="微信"
                    )
                    if window.Exists(0, 0):
                        self.wechat_window = window
                        logger.info("通过窗口标题找到微信窗口")
                except:
                    pass
            
            # 方法3: 尝试查找所有窗口中包含"WeChat"或"微信"的窗口
            if self.wechat_window is None:
                logger.info("尝试搜索所有窗口...")
                try:
                    def find_wechat_in_all_windows():
                        windows = []
                        def callback(control, depth):
                            if depth == 1:
                                try:
                                    name = control.Name.lower()
                                    class_name = control.ClassName.lower()
                                    if 'wechat' in name or '微信' in name or 'wechat' in class_name:
                                        windows.append(control)
                                except:
                                    pass
                            return True
                        
                        auto.WalkControl(auto.GetRootControl(), callback, maxDepth=1)
                        return windows
                    
                    wechat_windows = find_wechat_in_all_windows()
                    if wechat_windows:
                        self.wechat_window = wechat_windows[0]
                        logger.info(f"通过全局搜索找到微信窗口: {self.wechat_window.Name}")
                except Exception as e:
                    logger.warning(f"全局搜索失败: {e}")
            
            # 检查是否找到窗口
            if self.wechat_window is None:
                logger.error("未找到微信窗口！")
                logger.error("请确保：")
                logger.error("  1. 微信已经启动")
                logger.error("  2. 微信已经登录")
                logger.error("  3. 微信窗口没有被最小化")
                logger.error("")
                logger.error("建议：运行 python diagnose_wechat.py 进行诊断")
                return False
            
            # 激活窗口
            try:
                self.wechat_window.SetTopmost(True)
                time.sleep(0.5)
                self.wechat_window.SetTopmost(False)
                self.wechat_window.SetFocus()
                logger.info(f"成功激活微信窗口: {self.wechat_window.Name}")
                return True
            except Exception as e:
                logger.warning(f"激活窗口时出错: {e}，但窗口已找到，继续执行...")
                return True
                
        except Exception as e:
            logger.error(f"查找微信窗口时出错: {e}")
            return False
    
    def open_moments(self) -> bool:
        """
        打开微信朋友圈
        
        Returns:
            是否成功打开朋友圈
        """
        try:
            logger.info("尝试打开朋友圈...")
            
            # 确保微信窗口处于活动状态
            self.wechat_window.SetFocus()
            time.sleep(0.5)
            
            # 方法1: 查找"朋友圈"按钮并点击
            moments_button = self.wechat_window.ButtonControl(Name="朋友圈")
            if moments_button.Exists(0, 0):
                moments_button.Click()
                logger.info("通过按钮点击打开朋友圈")
                time.sleep(2)
                return True
            
            # 方法2: 尝试通过导航栏查找
            nav_bar = self.wechat_window.PaneControl(Name="导航")
            if nav_bar.Exists(0, 0):
                moments_item = nav_bar.ListItemControl(Name="朋友圈")
                if moments_item.Exists(0, 0):
                    moments_item.Click()
                    logger.info("通过导航栏打开朋友圈")
                    time.sleep(2)
                    return True
            
            # 方法3: 尝试通过文本查找
            moments_text = self.wechat_window.TextControl(Name="朋友圈")
            if moments_text.Exists(0, 0):
                moments_text.Click()
                logger.info("通过文本控件打开朋友圈")
                time.sleep(2)
                return True
            
            logger.warning("未找到朋友圈入口，请手动打开朋友圈窗口")
            logger.info("等待10秒，请手动打开朋友圈...")
            time.sleep(10)
            return True
            
        except Exception as e:
            logger.error(f"打开朋友圈时出错: {e}")
            logger.info("请手动打开朋友圈窗口...")
            time.sleep(10)
            return True
    
    def find_moments_window(self):
        """查找朋友圈窗口"""
        try:
            # 朋友圈窗口可能是独立窗口
            moments_window = auto.WindowControl(
                searchDepth=1,
                Name="朋友圈"
            )
            
            if moments_window.Exists(0, 0):
                logger.info("找到朋友圈窗口")
                return moments_window
            
            # 如果没有独立窗口，可能是在主窗口中
            return self.wechat_window
            
        except Exception as e:
            logger.warning(f"查找朋友圈窗口时出错: {e}")
            return self.wechat_window
    
    def extract_moment_item(self, item_control) -> Dict:
        """
        提取单条朋友圈信息
        
        Args:
            item_control: UI控件
            
        Returns:
            朋友圈数据字典
        """
        try:
            moment_data = {
                "timestamp": datetime.now().isoformat(),
                "author": "",
                "content": "",
                "images": [],
                "time": "",
                "likes": [],
                "comments": []
            }
            
            # 尝试获取发布者名称
            try:
                author = item_control.TextControl(foundIndex=1)
                if author.Exists(0, 0):
                    moment_data["author"] = author.Name
            except:
                pass
            
            # 尝试获取文本内容
            try:
                all_texts = item_control.GetChildren()
                for child in all_texts:
                    if isinstance(child, auto.TextControl):
                        text = child.Name
                        if text and len(text) > 0:
                            if not moment_data["content"]:
                                moment_data["content"] = text
                            elif "小时前" in text or "分钟前" in text or "天前" in text:
                                moment_data["time"] = text
            except:
                pass
            
            return moment_data
            
        except Exception as e:
            logger.warning(f"提取朋友圈项目时出错: {e}")
            return None
    
    def scroll_and_collect(self, moments_window, scroll_count: int = 10, delay: float = 1.5):
        """
        滚动朋友圈并收集数据
        
        Args:
            moments_window: 朋友圈窗口控件
            scroll_count: 滚动次数
            delay: 每次滚动后的延迟（秒）
        """
        logger.info(f"开始收集朋友圈数据，计划滚动 {scroll_count} 次")
        
        try:
            # 查找可滚动区域
            scroll_area = moments_window.PaneControl()
            if not scroll_area.Exists(0, 0):
                scroll_area = moments_window
            
            for i in range(scroll_count):
                logger.info(f"第 {i+1}/{scroll_count} 次滚动")
                
                # 获取当前页面的所有列表项
                try:
                    # 尝试查找朋友圈列表项
                    list_items = moments_window.ListControl()
                    if list_items.Exists(0, 0):
                        items = list_items.GetChildren()
                        logger.info(f"找到 {len(items)} 个可能的朋友圈项目")
                        
                        for item in items:
                            moment_data = self.extract_moment_item(item)
                            if moment_data and moment_data["author"]:
                                # 检查是否已存在（简单去重）
                                is_duplicate = False
                                for existing in self.moments_data:
                                    if (existing["author"] == moment_data["author"] and 
                                        existing["content"] == moment_data["content"]):
                                        is_duplicate = True
                                        break
                                
                                if not is_duplicate:
                                    self.moments_data.append(moment_data)
                                    logger.info(f"收集到朋友圈: {moment_data['author']} - {moment_data['content'][:30]}...")
                except Exception as e:
                    logger.warning(f"提取列表项时出错: {e}")
                
                # 滚动页面
                try:
                    # 使用鼠标滚轮滚动
                    scroll_area.WheelDown(wheelTimes=3, waitTime=0.1)
                    time.sleep(delay)
                except Exception as e:
                    logger.warning(f"滚动页面时出错: {e}")
                
        except Exception as e:
            logger.error(f"收集数据时出错: {e}")
    
    def save_data(self):
        """保存收集的数据到本地"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 保存为JSON
        json_file = self.save_dir / f"moments_{timestamp}.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(self.moments_data, f, ensure_ascii=False, indent=2)
        logger.info(f"数据已保存到 JSON: {json_file}")
        
        # 保存为CSV
        if self.moments_data:
            csv_file = self.save_dir / f"moments_{timestamp}.csv"
            df = pd.DataFrame(self.moments_data)
            df.to_csv(csv_file, index=False, encoding='utf-8-sig')
            logger.info(f"数据已保存到 CSV: {csv_file}")
        
        logger.info(f"共收集 {len(self.moments_data)} 条朋友圈记录")
    
    def run(self, scroll_count: int = 10):
        """
        运行完整的采集流程
        
        Args:
            scroll_count: 滚动次数，决定采集的数据量
        """
        logger.info("=" * 50)
        logger.info("微信朋友圈自动化采集开始")
        logger.info("=" * 50)
        
        # 1. 查找微信窗口
        if not self.find_wechat_window():
            logger.error("无法找到微信窗口，程序退出")
            return
        
        # 2. 打开朋友圈
        if not self.open_moments():
            logger.error("无法打开朋友圈，程序退出")
            return
        
        # 3. 查找朋友圈窗口
        moments_window = self.find_moments_window()
        
        # 4. 滚动并收集数据
        self.scroll_and_collect(moments_window, scroll_count=scroll_count)
        
        # 5. 保存数据
        self.save_data()
        
        logger.info("=" * 50)
        logger.info("微信朋友圈自动化采集完成")
        logger.info("=" * 50)


def main():
    """主函数"""
    # 创建采集器实例
    scraper = WeChatMomentsScraper(save_dir="moments_data")
    
    # 运行采集，默认滚动10次
    # 可以根据需要调整滚动次数，次数越多采集的数据越多
    scraper.run(scroll_count=20)


if __name__ == "__main__":
    main()

