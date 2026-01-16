@echo off
chcp 65001 >nul
title 打印参数程序

echo ========================================
echo     打印参数快速匹配程序
echo ========================================

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python!
    pause
    exit /b 1
)

echo 正在启动程序...
echo.

python main.py

echo.
pause
