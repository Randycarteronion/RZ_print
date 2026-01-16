@echo off
REM 使用UTF-8编码
chcp 65001 >nul
setlocal enabledelayedexpansion
title 打印参数程序

echo ========================================
echo     打印参数快速匹配程序
echo ========================================

REM 设置工作目录为脚本所在目录
cd /d "%~dp0"

echo [1] 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python!
    echo 请安装Python 3.6或更高版本
    pause
    exit /b 1
)

echo [2] 检查必要文件...
if not exist "main.py" (
    echo 错误: 未找到main.py文件!
    pause
    exit /b 1
)

echo [3] 检查配置文件...
if not exist "print_configs.json" (
    echo {} > print_configs.json
    echo 已创建默认配置文件
)

echo [4] 启动程序...
echo 注意: 本程序仅用于参数设置，不需要实际连接打印机
echo 按任意键开始运行程序...
pause >nul

echo.
echo ========================================
echo.

REM 运行主程序
python main.py

echo.
echo ========================================
echo 程序已结束
echo ========================================
pause