@echo off
chcp 65001 >nul
title 打印参数匹配程序

echo ========================================
echo     打印参数快速匹配程序
echo ========================================

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python!
    echo 请安装Python 3.6或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 检查Python版本
python -c "import sys; exit(0) if sys.version_info >= (3, 6) else exit(1)" >nul 2>&1
if errorlevel 1 (
    echo 错误: Python版本过低!
    echo 需要Python 3.6或更高版本
    pause
    exit /b 1
)

REM 检查必要文件
if not exist "main.py" (
    echo 错误: 未找到main.py文件!
    pause
    exit /b 1
)

echo 正在启动程序...
echo.

REM 运行主程序
python main.py

echo.
echo ========================================
echo 程序已结束
echo ========================================
pause