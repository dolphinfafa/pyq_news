@echo off
chcp 65001
cls

echo ========================================
echo 微信窗口问题 - 自动诊断和修复
echo ========================================
echo.
echo 此工具将帮助您解决"无法找到微信窗口"的问题
echo.
echo 请确保：
echo  1. 微信已经打开并登录
echo  2. 微信窗口没有最小化
echo  3. 可以看到微信的聊天列表
echo.
pause

cls
echo ========================================
echo 步骤1: 检查依赖安装
echo ========================================
echo.

python check_installation.py

echo.
echo ========================================
echo 步骤2: 运行诊断工具
echo ========================================
echo.
echo 诊断工具会扫描并找到您的微信窗口
echo 然后会询问是否自动更新配置
echo 请选择 y (是) 来自动修复
echo.
pause

python diagnose_wechat.py

echo.
echo ========================================
echo 诊断完成！
echo ========================================
echo.
echo 如果诊断成功并且您选择了自动更新配置，
echo 现在可以运行采集脚本了：
echo.
echo   python wechat_moments_scraper.py
echo.
echo 或者双击 run_scraper.bat
echo.
pause

