"""
使用示例脚本
演示如何使用微信朋友圈采集工具的各种功能
"""

from wechat_moments_scraper import WeChatMomentsScraper
from data_manager import MomentsDataManager
from loguru import logger


def example_1_basic_scraping():
    """示例1: 基础采集功能"""
    print("\n" + "="*50)
    print("示例1: 基础朋友圈采集")
    print("="*50)
    
    # 创建采集器实例
    scraper = WeChatMomentsScraper(save_dir="moments_data")
    
    # 运行采集，滚动20次
    scraper.run(scroll_count=20)
    
    print("采集完成！数据已保存到 moments_data 目录")


def example_2_custom_scraping():
    """示例2: 自定义参数采集"""
    print("\n" + "="*50)
    print("示例2: 自定义参数采集")
    print("="*50)
    
    # 创建采集器，使用自定义目录
    scraper = WeChatMomentsScraper(save_dir="my_custom_data")
    
    # 更多滚动次数，采集更多数据
    scraper.run(scroll_count=50)
    
    print("采集完成！数据已保存到 my_custom_data 目录")


def example_3_data_statistics():
    """示例3: 数据统计"""
    print("\n" + "="*50)
    print("示例3: 数据统计和分析")
    print("="*50)
    
    manager = MomentsDataManager(data_dir="moments_data")
    
    # 获取统计信息
    stats = manager.get_statistics()
    
    print(f"\n总朋友圈数: {stats['total_moments']}")
    print(f"总作者数: {stats['total_authors']}")
    print(f"数据文件数: {stats['data_files']}")
    
    # 显示作者排行
    if stats.get('authors_list'):
        print("\n作者发帖排行榜（前10名）:")
        print("-" * 40)
        for i, (author, count) in enumerate(list(stats['authors_list'].items())[:10], 1):
            print(f"{i}. {author}: {count} 条")


def example_4_search_data():
    """示例4: 数据搜索"""
    print("\n" + "="*50)
    print("示例4: 搜索朋友圈数据")
    print("="*50)
    
    manager = MomentsDataManager(data_dir="moments_data")
    
    # 按作者搜索
    print("\n按作者搜索示例:")
    author_name = "张三"  # 替换为实际的作者名
    results = manager.search_by_author(author_name)
    print(f"找到 {len(results)} 条来自 '{author_name}' 的朋友圈")
    
    # 按关键词搜索
    print("\n按关键词搜索示例:")
    keyword = "旅游"  # 替换为你想搜索的关键词
    results = manager.search_by_keyword(keyword)
    print(f"找到 {len(results)} 条包含 '{keyword}' 的朋友圈")
    
    # 显示前3条结果
    if results:
        print("\n前3条搜索结果:")
        print("-" * 40)
        for i, item in enumerate(results[:3], 1):
            print(f"\n{i}. 作者: {item.get('author', '未知')}")
            print(f"   内容: {item.get('content', '')[:50]}...")
            print(f"   时间: {item.get('time', '未知')}")


def example_5_export_data():
    """示例5: 导出数据"""
    print("\n" + "="*50)
    print("示例5: 导出数据到Excel")
    print("="*50)
    
    manager = MomentsDataManager(data_dir="moments_data")
    
    # 导出所有数据到Excel
    try:
        manager.export_to_excel()
        print("数据已成功导出到Excel文件")
    except Exception as e:
        print(f"导出失败: {e}")
        print("请确保已安装 openpyxl: pip install openpyxl")


def example_6_clean_duplicates():
    """示例6: 清理重复数据"""
    print("\n" + "="*50)
    print("示例6: 清理重复数据")
    print("="*50)
    
    manager = MomentsDataManager(data_dir="moments_data")
    
    # 清理重复数据
    manager.clean_duplicates()
    print("重复数据清理完成")


def example_7_latest_data():
    """示例7: 获取最新数据"""
    print("\n" + "="*50)
    print("示例7: 查看最新采集的数据")
    print("="*50)
    
    manager = MomentsDataManager(data_dir="moments_data")
    
    # 获取最新的采集数据
    latest_data = manager.get_latest_data()
    
    print(f"最新采集共 {len(latest_data)} 条朋友圈")
    
    # 显示前5条
    if latest_data:
        print("\n最新的5条朋友圈:")
        print("-" * 40)
        for i, item in enumerate(latest_data[:5], 1):
            print(f"\n{i}. 作者: {item.get('author', '未知')}")
            print(f"   内容: {item.get('content', '')[:60]}...")
            print(f"   时间: {item.get('time', '未知')}")


def main():
    """主函数 - 运行所有示例"""
    print("\n" + "="*60)
    print("微信朋友圈采集工具 - 使用示例")
    print("="*60)
    
    while True:
        print("\n请选择要运行的示例:")
        print("1. 基础采集功能")
        print("2. 自定义参数采集")
        print("3. 数据统计和分析")
        print("4. 搜索朋友圈数据")
        print("5. 导出数据到Excel")
        print("6. 清理重复数据")
        print("7. 查看最新采集数据")
        print("0. 退出")
        
        choice = input("\n请输入选项 (0-7): ").strip()
        
        if choice == "1":
            example_1_basic_scraping()
        elif choice == "2":
            example_2_custom_scraping()
        elif choice == "3":
            example_3_data_statistics()
        elif choice == "4":
            example_4_search_data()
        elif choice == "5":
            example_5_export_data()
        elif choice == "6":
            example_6_clean_duplicates()
        elif choice == "7":
            example_7_latest_data()
        elif choice == "0":
            print("\n感谢使用！再见！")
            break
        else:
            print("\n无效的选项，请重新选择")
        
        input("\n按回车键继续...")


if __name__ == "__main__":
    main()

