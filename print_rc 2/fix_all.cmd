@echo off
chcp 936 >nul
title 一键修复工具

echo 正在修复打印参数程序...
echo.

REM 1. 创建正确的目录结构
if not exist "data" mkdir data
if not exist "data\configs" mkdir data\configs
if not exist "core" mkdir core
if not exist "utils" mkdir utils

echo 1. 目录结构创建完成

REM 2. 创建修复后的启动脚本
echo 2. 创建启动脚本...

(
echo @echo off
echo chcp 936 ^>nul
echo title 打印参数程序
echo.
echo cd /d "%%~dp0"
echo.
echo echo 正在启动程序...
echo python main.py
echo pause
) > print_program.cmd

echo 创建 print_program.cmd

REM 3. 检查Python环境
echo.
echo 3. 检查Python环境...
python --version 2>nul
if errorlevel 1 (
    echo 错误: Python未安装
    echo 请先安装Python
    pause
    exit /b 1
)

echo Python环境正常

REM 4. 创建最小化的Python程序测试
echo.
echo 4. 测试Python运行...

(
echo # -*- coding: utf-8 -*-
echo print("打印参数程序测试")
echo print("=" * 40)
echo print("Python版本:", __import__('sys').version)
echo print("当前目录:", __import__('os').getcwd())
echo print("=" * 40)
echo input("按回车键继续...")
) > test.py

python test.py

del test.py

echo.
echo ========================================
echo 修复完成!
echo ========================================
echo.
echo 现在可以:
echo 1. 双击 print_program.cmd 运行程序
echo 2. 或运行 python main.py
echo.
pause