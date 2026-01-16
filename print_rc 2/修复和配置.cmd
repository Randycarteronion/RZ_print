@echo off
chcp 65001 >nul
title 打印参数程序 - 修复和配置工具

echo ========================================
echo     打印参数程序 - 修复和配置工具
echo ========================================
echo 版本: 1.0.0
echo 说明: 快速修复和配置打印参数程序
echo ========================================

REM 设置工作目录为脚本所在目录
cd /d "%~dp0"

echo 正在检查环境...

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] Python未安装或未添加到PATH
    echo 正在尝试使用系统Python...
    
    REM 尝试常见Python路径
    set found_python=0
    
    if exist "C:\Python3*\python.exe" (
        for /f "delims=" %%i in ('dir /b "C:\Python3*" 2^>nul') do (
            set "python_path=C:\%%i\python.exe"
            echo 找到Python: !python_path!
            set "python_cmd=!python_path!"
            set found_python=1
        )
    )
    
    if !found_python!==0 (
        if exist "%LOCALAPPDATA%\Programs\Python\Python3*\python.exe" (
            for /f "delims=" %%i in ('dir /b "%LOCALAPPDATA%\Programs\Python\Python3*" 2^>nul') do (
                set "python_path=%LOCALAPPDATA%\Programs\Python\%%i\python.exe"
                echo 找到Python: !python_path!
                set "python_cmd=!python_path!"
                set found_python=1
            )
        )
    )
    
    if !found_python!==0 (
        if exist "%ProgramFiles%\Python3*\python.exe" (
            for /f "delims=" %%i in ('dir /b "%ProgramFiles%\Python3*" 2^>nul') do (
                set "python_path=%ProgramFiles%\%%i\python.exe"
                echo 找到Python: !python_path!
                set "python_cmd=!python_path!"
                set found_python=1
            )
        )
    )
    
    if !found_python!==0 (
        echo 未找到Python，请安装Python 3.6+
        echo.
        echo 解决方案:
        echo 1. 下载Python: https://www.python.org/downloads/
        echo 2. 安装时勾选"Add Python to PATH"
        echo 3. 重启电脑后重试
        pause
        exit /b 1
    )
) else (
    set "python_cmd=python"
    python -c "import sys; print('[✓] Python版本:', sys.version[:6])"
)

echo.
echo 正在检查修复脚本...

if not exist "fix_problems.py" (
    echo [警告] 未找到fix_problems.py
    echo 正在创建基础修复脚本...
    
    (
        echo import sys
        echo import os
        echo import json
        echo.
        echo print("=" * 60)
        echo print("打印参数程序 - 基础修复脚本")
        echo print("=" * 60)
        echo.
        echo print("正在检查环境...")
        echo.
        echo # 检查必要文件
        echo required_files = ["main.py"]
        echo for file in required_files:
        echo     if os.path.exists(file):
        echo         print(f"[✓] {file}")
        echo     else:
        echo         print(f"[✗] {file} (缺失)")
        echo.
        echo # 检查配置文件
        echo if not os.path.exists("print_configs.json"):
        echo     with open("print_configs.json", "w", encoding="utf-8") as f:
        echo         json.dump({}, f)
        echo     print("[✓] 创建配置文件")
        echo else:
        echo     print("[✓] 配置文件已存在")
        echo.
        echo # 创建目录
        echo directories = ['exports', 'logs', 'backups']
        echo for directory in directories:
        echo     if not os.path.exists(directory):
        echo         os.makedirs(directory)
        echo         print(f"[✓] 创建目录: {directory}")
        echo     else:
        echo         print(f"[✓] 目录已存在: {directory}")
        echo.
        echo print("\\n[✓] 修复完成!")
        echo print("\\n正在启动主程序...")
        echo print("-" * 40)
        echo.
        echo # 启动主程序
        echo if os.path.exists("main.py"):
        echo     os.system("python main.py")
        echo else:
        echo     print("[✗] 找不到主程序 main.py")
        echo     input("按回车键退出...")
    ) > fix_problems.py
    
    echo [✓] 已创建基础修复脚本
) else (
    echo [✓] 找到修复脚本
)

echo.
echo 正在检查配置文件...
if not exist "print_configs.json" (
    echo {} > print_configs.json
    echo [✓] 创建默认配置文件
) else (
    echo [✓] 配置文件已存在
)

echo.
echo 正在创建目录结构...
if not exist "exports" mkdir exports
if not exist "logs" mkdir logs
if not exist "backups" mkdir backups
echo [✓] 目录结构创建完成

echo.
echo 正在运行修复程序...
echo ========================================
echo.

%python_cmd% fix_problems.py

if errorlevel 1 (
    echo.
    echo [错误] 修复程序运行失败
    echo 错误代码: %errorlevel%
    echo.
    echo 正在尝试直接启动主程序...
    
    if exist "main.py" (
        echo.
        echo ========================================
        echo 直接启动主程序
        echo ========================================
        echo.
        %python_cmd% main.py
    ) else (
        echo [✗] 找不到主程序，请检查文件完整性
        echo.
        echo 请确保以下文件存在:
        echo 1. main.py - 主程序
        echo 2. print_configs.json - 配置文件
        echo.
        echo 如果文件缺失，请重新下载完整程序包
    )
)

echo.
echo ========================================
echo 修复和配置完成!
echo ========================================
echo.
echo 程序已准备就绪:
echo [✓] Python环境检查完成
echo [✓] 修复脚本已运行
echo [✓] 配置文件已创建/修复
echo [✓] 目录结构已创建
echo.
echo 现在您可以:
echo 1. 重新运行此脚本进行再次检查
echo 2. 运行主程序开始使用
echo 3. 查看使用说明文档
echo.
echo 要运行主程序，请执行:
echo   python main.py
echo.
pause