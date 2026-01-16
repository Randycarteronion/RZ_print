@echo off
chcp 65001 >nul
title 打印参数程序 - 快速启动

echo ========================================
echo     打印参数程序快速启动
echo ========================================

echo 步骤1: 检查环境...
python auto_setup.py

if errorlevel 1 (
    echo.
    echo 环境设置失败!
    pause
    exit /b 1
)

echo.
echo 步骤2: 启动程序...
echo.
pause
call run.cmd