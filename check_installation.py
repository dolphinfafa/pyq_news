"""
安装检查脚本
验证所有依赖是否正确安装
"""

import sys


def check_python_version():
    """检查Python版本"""
    print("检查Python版本...")
    version = sys.version_info
    print(f"  当前版本: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 8:
        print("  ✓ Python版本符合要求 (>= 3.8)")
        return True
    else:
        print("  ✗ Python版本过低，建议使用 Python 3.10+")
        return False


def check_dependencies():
    """检查依赖包"""
    print("\n检查依赖包...")
    
    dependencies = {
        "uiautomation": "UI自动化核心库",
        "pywinauto": "Windows自动化库",
        "pyautogui": "GUI自动化库",
        "Pillow": "图像处理库",
        "cv2": "OpenCV库",
        "pandas": "数据处理库",
        "numpy": "数值计算库",
        "loguru": "日志库",
        "dotenv": "环境变量库"
    }
    
    all_installed = True
    
    for package, description in dependencies.items():
        try:
            if package == "cv2":
                __import__("cv2")
            elif package == "Pillow":
                __import__("PIL")
            elif package == "dotenv":
                __import__("dotenv")
            else:
                __import__(package)
            print(f"  ✓ {package:20s} - {description}")
        except ImportError:
            print(f"  ✗ {package:20s} - {description} (未安装)")
            all_installed = False
    
    return all_installed


def check_wechat():
    """检查微信是否运行"""
    print("\n检查微信状态...")
    
    try:
        import uiautomation as auto
        
        wechat_window = auto.WindowControl(
            searchDepth=1,
            ClassName="WeChatMainWndForPC"
        )
        
        if wechat_window.Exists(0, 0):
            print("  ✓ 检测到微信正在运行")
            print(f"  窗口标题: {wechat_window.Name}")
            return True
        else:
            print("  ✗ 未检测到微信窗口")
            print("  提示: 请确保微信已启动并登录")
            return False
            
    except Exception as e:
        print(f"  ✗ 检查微信时出错: {e}")
        return False


def check_directories():
    """检查目录结构"""
    print("\n检查项目文件...")
    
    import os
    
    required_files = [
        "wechat_moments_scraper.py",
        "data_manager.py",
        "config.py",
        "requirements.txt",
        "README.md"
    ]
    
    all_exist = True
    
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} (文件缺失)")
            all_exist = False
    
    return all_exist


def main():
    """主函数"""
    print("="*60)
    print("微信朋友圈采集工具 - 安装检查")
    print("="*60)
    
    results = []
    
    # 检查Python版本
    results.append(("Python版本", check_python_version()))
    
    # 检查依赖包
    results.append(("依赖包", check_dependencies()))
    
    # 检查项目文件
    results.append(("项目文件", check_directories()))
    
    # 检查微信
    results.append(("微信状态", check_wechat()))
    
    # 总结
    print("\n" + "="*60)
    print("检查总结")
    print("="*60)
    
    all_passed = True
    for name, status in results:
        status_str = "✓ 通过" if status else "✗ 失败"
        print(f"{name:15s}: {status_str}")
        if not status:
            all_passed = False
    
    print("\n" + "="*60)
    if all_passed:
        print("✓ 所有检查通过！可以开始使用了")
        print("\n运行以下命令开始采集:")
        print("  python wechat_moments_scraper.py")
    else:
        print("✗ 部分检查未通过，请按照提示解决问题")
        print("\n如果依赖包未安装，请运行:")
        print("  pip install -r requirements.txt")
        print("\n如果微信未运行，请:")
        print("  1. 打开Windows版微信")
        print("  2. 登录你的账号")
        print("  3. 不要最小化窗口")
    print("="*60)


if __name__ == "__main__":
    main()

