"""
故障排除向导
帮助解决常见问题
"""

import os
import sys


def clear_screen():
    """清屏"""
    os.system('cls' if os.name == 'nt' else 'clear')


def check_wechat_running():
    """检查微信是否运行"""
    print("\n【检查1】微信是否正在运行？")
    print("-" * 60)
    
    try:
        import uiautomation as auto
        
        # 尝试查找微信进程
        import psutil
        wechat_running = False
        
        for proc in psutil.process_iter(['name']):
            try:
                if 'wechat' in proc.info['name'].lower():
                    wechat_running = True
                    print(f"✓ 找到微信进程: {proc.info['name']}")
            except:
                pass
        
        if not wechat_running:
            print("✗ 未找到微信进程")
            print("\n解决方案: 请先启动微信客户端")
            return False
        
        return True
        
    except ImportError:
        print("⚠ 无法检查进程 (需要安装 psutil)")
        print("\n请手动确认: 微信是否正在运行？")
        choice = input("是否正在运行？(y/n): ").strip().lower()
        return choice == 'y'


def run_diagnosis():
    """运行诊断工具"""
    print("\n【诊断】运行微信窗口诊断工具")
    print("-" * 60)
    print("正在启动诊断工具...")
    print()
    
    os.system('python diagnose_wechat.py')


def check_dependencies():
    """检查依赖"""
    print("\n【检查2】检查依赖包安装")
    print("-" * 60)
    
    try:
        import uiautomation
        print("✓ uiautomation 已安装")
        return True
    except ImportError:
        print("✗ uiautomation 未安装")
        print("\n解决方案: 运行以下命令安装依赖")
        print("  pip install -r requirements.txt")
        return False


def show_wechat_checklist():
    """显示微信状态检查清单"""
    print("\n【检查清单】请确认以下事项")
    print("-" * 60)
    
    checklist = [
        "微信已经启动",
        "微信已经登录（不是扫码页面）",
        "微信窗口没有被最小化",
        "微信窗口没有被其他窗口完全遮挡",
        "您有管理员权限（如果有UAC提示请允许）"
    ]
    
    all_ok = True
    
    for i, item in enumerate(checklist, 1):
        print(f"{i}. {item}")
        choice = input(f"   确认完成？(y/n): ").strip().lower()
        if choice != 'y':
            all_ok = False
            print(f"   ⚠ 请先完成此项")
    
    return all_ok


def main():
    """主函数"""
    clear_screen()
    
    print("="*60)
    print("微信朋友圈采集工具 - 故障排除向导")
    print("="*60)
    
    # 步骤1: 检查依赖
    if not check_dependencies():
        print("\n请先安装依赖，然后重新运行此工具")
        return
    
    # 步骤2: 显示检查清单
    print("\n" + "="*60)
    if not show_wechat_checklist():
        print("\n⚠ 请完成所有检查项后再继续")
        input("\n按回车键退出...")
        return
    
    # 步骤3: 检查微信是否运行
    print("\n" + "="*60)
    if not check_wechat_running():
        input("\n按回车键退出...")
        return
    
    # 步骤4: 运行诊断
    print("\n" + "="*60)
    print("前置检查完成，现在运行详细诊断...")
    input("\n按回车键开始诊断...")
    
    run_diagnosis()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n用户中断")
    except Exception as e:
        print(f"\n发生错误: {e}")
        import traceback
        traceback.print_exc()

