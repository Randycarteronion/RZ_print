@echo off
REM 设置中文环境
chcp 936 >nul
title 打印参数程序

REM 进入脚本所在目录
cd /d "%~dp0"

echo ========================================
echo     打印参数快速匹配程序
echo ========================================

echo 正在检查环境...

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python!
    echo 请安装Python 3.6或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Python检查通过
echo.

REM 检查main.py文件
if not exist "main.py" (
    echo 错误: 找不到主程序文件 main.py
    pause
    exit /b 1
)

echo 正在启动程序...
echo ========================================
echo.

python main.py

echo.
echo ========================================
echo 程序运行结束
echo ========================================
pause