@echo off
:: 设置为黑色背景 (默认色)
color 07
title 打印参数自动化工具

:: 解决乱码：强制使用中文代码页
chcp 936 >nul

cd /d "%~dp0"

echo ----------------------------------------
echo 正在执行开机环境自检...
echo ----------------------------------------

:: 运行 Python 程序
python main.py

if %errorlevel% neq 0 (
    echo.
    echo [错误] 程序运行中发生故障。
    pause
)