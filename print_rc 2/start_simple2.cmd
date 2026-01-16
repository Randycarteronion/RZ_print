@echo off
chcp 65001 >nul
title 打印参数程序 - 简化版

echo 正在启动...
cd /d "%~dp0"

REM 创建必要的配置文件（如果不存在）
if not exist print_configs.json (
    echo {} > print_configs.json
)

REM 直接运行Python程序
python main.py

if errorlevel 1 (
    echo.
    echo 程序运行出错! 错误代码: %errorlevel%
    echo 正在尝试自动修复...
    
    REM 备份并重建配置文件
    if exist print_configs.json (
        copy print_configs.json print_configs.json.backup
        echo {} > print_configs.json
    )
    
    echo 修复完成，请重新运行程序
)

pause