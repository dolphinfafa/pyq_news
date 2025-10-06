"""
微信窗口诊断工具
帮助找到微信窗口的正确属性
"""

import uiautomation as auto
from loguru import logger
import sys


def find_all_windows():
    """列出所有顶层窗口"""
    print("\n" + "="*60)
    print("正在扫描所有窗口...")
    print("="*60)
    
    windows = []
    
    # 获取所有顶层窗口
    def enum_windows_callback(control, depth):
        if depth == 1:  # 只获取顶层窗口
            try:
                window_info = {
                    'Name': control.Name,
                    'ClassName': control.ClassName,
                    'AutomationId': control.AutomationId,
                    'ControlType': control.ControlTypeName,
                    'ProcessId': control.ProcessId
                }
                windows.append(window_info)
            except:
                pass
        return True
    
    auto.WalkControl(auto.GetRootControl(), enum_windows_callback, maxDepth=1)
    
    return windows


def find_wechat_windows():
    """查找可能的微信窗口"""
    print("\n正在查找微信相关窗口...")
    print("-"*60)
    
    all_windows = find_all_windows()
    wechat_windows = []
    
    # 可能的微信窗口关键词
    wechat_keywords = ['wechat', '微信', 'weixin']
    
    for win in all_windows:
        name_lower = win['Name'].lower()
        class_lower = win['ClassName'].lower()
        
        # 检查是否包含微信关键词
        is_wechat = False
        for keyword in wechat_keywords:
            if keyword in name_lower or keyword in class_lower:
                is_wechat = True
                break
        
        if is_wechat:
            wechat_windows.append(win)
    
    return wechat_windows


def test_window_access(class_name):
    """测试是否能访问指定类名的窗口"""
    try:
        window = auto.WindowControl(searchDepth=1, ClassName=class_name)
        if window.Exists(0, 0):
            print(f"  ✓ 成功访问窗口")
            print(f"    窗口标题: {window.Name}")
            return True
        else:
            print(f"  ✗ 窗口不存在")
            return False
    except Exception as e:
        print(f"  ✗ 访问失败: {e}")
        return False


def main():
    """主函数"""
    print("="*60)
    print("微信窗口诊断工具")
    print("="*60)
    print("\n提示: 请确保微信已经打开并登录")
    
    # 1. 查找所有微信相关窗口
    wechat_windows = find_wechat_windows()
    
    if not wechat_windows:
        print("\n⚠️  未找到微信相关窗口！")
        print("\n请检查:")
        print("  1. 微信是否已启动")
        print("  2. 微信是否已登录")
        print("  3. 微信窗口是否被最小化")
        print("\n正在列出所有窗口（前20个）...")
        print("-"*60)
        
        all_windows = find_all_windows()
        for i, win in enumerate(all_windows[:20], 1):
            if win['Name']:  # 只显示有标题的窗口
                print(f"{i}. {win['Name'][:50]}")
                print(f"   ClassName: {win['ClassName']}")
                print()
    else:
        print(f"\n✓ 找到 {len(wechat_windows)} 个微信相关窗口:")
        print("-"*60)
        
        for i, win in enumerate(wechat_windows, 1):
            print(f"\n窗口 {i}:")
            print(f"  标题: {win['Name']}")
            print(f"  类名: {win['ClassName']}")
            print(f"  控件类型: {win['ControlType']}")
            print(f"  进程ID: {win['ProcessId']}")
            
            # 测试访问
            print(f"\n  测试访问...")
            test_window_access(win['ClassName'])
    
    # 2. 测试常见的微信窗口类名
    print("\n" + "="*60)
    print("测试常见的微信窗口类名")
    print("="*60)
    
    common_class_names = [
        "WeChatMainWndForPC",
        "WeChatLoginWndForPC", 
        "WeChatWindow",
        "WeChatMainWindow",
        "Chrome_WidgetWin_1",
        "Chrome_WidgetWin_0"
    ]
    
    working_classes = []
    
    for class_name in common_class_names:
        print(f"\n测试: {class_name}")
        if test_window_access(class_name):
            working_classes.append(class_name)
    
    # 3. 生成配置建议
    print("\n" + "="*60)
    print("诊断结果和建议")
    print("="*60)
    
    if working_classes:
        print(f"\n✓ 找到可用的窗口类名:")
        for class_name in working_classes:
            print(f"  - {class_name}")
        
        print(f"\n建议修改 config.py 文件:")
        print(f"WECHAT_CLASS_NAME = \"{working_classes[0]}\"")
        
        # 自动生成修改后的配置
        print(f"\n是否自动更新配置文件? (y/n): ", end='')
        choice = input().strip().lower()
        
        if choice == 'y':
            update_config(working_classes[0])
    elif wechat_windows:
        print(f"\n⚠️  找到微信窗口，但无法通过常见类名访问")
        print(f"\n建议修改 config.py 文件:")
        print(f"WECHAT_CLASS_NAME = \"{wechat_windows[0]['ClassName']}\"")
        
        print(f"\n是否自动更新配置文件? (y/n): ", end='')
        choice = input().strip().lower()
        
        if choice == 'y':
            update_config(wechat_windows[0]['ClassName'])
    else:
        print("\n✗ 未找到微信窗口")
        print("\n请按以下步骤操作:")
        print("  1. 打开微信客户端")
        print("  2. 登录你的账号")
        print("  3. 确保窗口没有最小化")
        print("  4. 重新运行此诊断工具")
    
    print("\n" + "="*60)


def update_config(class_name):
    """自动更新配置文件"""
    try:
        with open('config.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 替换窗口类名
        import re
        new_content = re.sub(
            r'WECHAT_CLASS_NAME = "[^"]*"',
            f'WECHAT_CLASS_NAME = "{class_name}"',
            content
        )
        
        with open('config.py', 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"\n✓ 配置文件已更新!")
        print(f"  WECHAT_CLASS_NAME = \"{class_name}\"")
        print(f"\n现在可以运行采集脚本了:")
        print(f"  python wechat_moments_scraper.py")
        
    except Exception as e:
        print(f"\n✗ 更新配置文件失败: {e}")
        print(f"\n请手动修改 config.py 文件:")
        print(f"  WECHAT_CLASS_NAME = \"{class_name}\"")


if __name__ == "__main__":
    main()

