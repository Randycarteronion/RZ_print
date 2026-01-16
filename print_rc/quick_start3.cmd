@echo off
chcp 65001 >nul
title 打印参数程序 - 快速启动

echo ========================================
echo     打印参数程序快速启动
echo ========================================

echo.
echo [1] 检查环境...
python auto_setup.py

if errorlevel 1 (
    echo.
    echo 环境设置失败!
    pause
    exit /b 1
)

echo.
echo [2] 自动启动主程序...
echo.

REM 检查main.py是否存在
if not exist "main.py" (
    echo 错误: 未找到main.py!
    pause
    exit /b 1
)

echo 正在启动主程序...
echo.

REM 直接启动主程序
python main.py

echo.
echo ========================================
echo 程序已结束
echo ========================================
pause