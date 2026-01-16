@echo off
REM 设置控制台代码页为UTF-8
chcp 65001 >nul
title 打印参数程序

echo ========================================
echo     打印参数快速匹配程序
echo ========================================

REM 设置工作目录为脚本所在目录
cd /d "%~dp0"

echo 正在检查环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python!
    echo 请安装Python 3.6或更高版本
    pause
    exit /b 1
)

echo Python检查通过
echo.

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
