@echo off
chcp 65001
echo ========================================
echo 微信朋友圈自动化采集工具
echo ========================================
echo.
echo 请确保：
echo 1. 微信已经在PC上登录
echo 2. 微信窗口没有最小化
echo.
echo 按任意键开始采集...
pause > nul

python wechat_moments_scraper.py

echo.
echo ========================================
echo 采集完成！
echo 数据保存在 moments_data 目录
echo ========================================
echo.
pause

