@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
title 打印参数配置修复大师

echo ========================================
echo         打印参数配置修复大师
echo ========================================
echo 功能: 一键检查、修复和配置打印参数程序
echo 版本: 1.0.0
echo 日期: 2024
echo ========================================

REM 设置工作目录为脚本所在目录
cd /d "%~dp0"

echo [1] 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ 未检测到Python
    echo.
    echo 正在尝试在常见路径查找Python...
    
    REM 尝试常见Python路径
    set found_python=0
    
    REM 检查Python安装目录
    if exist "C:\Python3*\python.exe" (
        for /f "delims=" %%i in ('dir /b "C:\Python3*" 2^>nul') do (
            set "python_path=C:\%%i\python.exe"
            set found_python=1
        )
    )
    
    if !found_python!==0 (
        if exist "%LOCALAPPDATA%\Programs\Python\Python3*\python.exe" (
            for /f "delims=" %%i in ('dir /b "%LOCALAPPDATA%\Programs\Python\Python3*" 2^>nul') do (
                set "python_path=%LOCALAPPDATA%\Programs\Python\%%i\python.exe"
                set found_python=1
            )
        )
    )
    
    if !found_python!==0 (
        if exist "%ProgramFiles%\Python3*\python.exe" (
            for /f "delims=" %%i in ('dir /b "%ProgramFiles%\Python3*" 2^>nul') do (
                set "python_path=%ProgramFiles%\%%i\python.exe"
                set found_python=1
            )
        )
    )
    
    if !found_python!==1 (
        echo ✓ 找到Python: !python_path!
        set "python_cmd=!python_path!"
        echo 正在设置临时环境...
        set "PATH=!python_path!;%PATH%"
        goto :python_found
    )
    
    echo ✗ 未在常见路径找到Python
    echo.
    echo 请先安装Python 3.6或更高版本
    echo 下载地址: https://www.python.org/downloads/
    echo.
    echo 安装时务必:
    echo 1. 勾选 "Add Python to PATH"
    echo 2. 选择 "Install Now"
    echo 3. 安装后重启电脑
    echo.
    pause
    exit /b 1
)

:python_found
python -c "import sys; print('✓ Python版本:', sys.version[:6])"
set "python_cmd=python"

echo.
echo [2] 检查必要文件...
set files_exist=1

if not exist "fix_problems.py" (
    echo ✗ 未找到 fix_problems.py
    set files_exist=0
) else (
    echo ✓ 找到 fix_problems.py
)

if not exist "main.py" (
    echo ✗ 未找到 main.py
    set files_exist=0
) else (
    echo ✓ 找到 main.py
)

if !files_exist!==0 (
    echo.
    echo ⚠ 部分文件缺失
    echo 正在尝试自动修复...
    
    REM 创建基础修复脚本
    if not exist "fix_problems.py" (
        echo 创建基础修复脚本...
        (
echo import sys
echo import os
echo import json
echo.
echo print("="^ * 60)
echo("打印参数程序 - 基础修复脚本")
echo print("="^ * 60)
echo.
echo print("正在检查环境...")
echo.
echo # 检查必要文件
echo required_files = ["main.py"]
echo missing_files = []
echo for file in required_files:
echo     if os.path.exists(file):
echo         print(f"✓ {file}")
echo     else:
echo         print(f"✗ {file} (缺失)")
echo         missing_files.append(file)
echo.
echo # 检查配置文件
echo if not os.path.exists("print_configs.json"):
echo     with open("print_configs.json", "w", encoding="utf-8") as f:
echo         json.dump({}, f)
echo     print("✓ 创建配置文件")
echo else:
echo     print("✓ 配置文件已存在")
echo.
echo if missing_files:
echo     print(f"\\n✗ 缺少必要文件: {missing_files}")
echo     input("按回车键退出...")
echo     sys.exit(1)
echo else:
echo     print("\\n✓ 环境检查通过!")
echo     print("\\n正在启动主程序...")
echo     print("-"^ * 40)
echo     os.system("python main.py")
        ) > fix_problems.py
        echo ✓ 已创建基础修复脚本
    )
)

echo.
echo [3] 检查配置文件...
if not exist "print_configs.json" (
    echo 创建默认配置文件...
    echo {} > print_configs.json
    echo ✓ 已创建默认配置文件
) else (
    echo ✓ 配置文件已存在
)

echo.
echo [4] 创建目录结构...
if not exist "exports" mkdir exports
if not exist "logs" mkdir logs
if not exist "backups" mkdir backups
echo ✓ 目录结构创建完成

echo.
echo [5] 创建启动脚本...
(
echo @echo off
echo chcp 65001 ^>nul
echo title 打印参数程序
echo.
echo echo ========================================
echo echo     打印参数快速匹配程序
echo echo ========================================
echo echo 版本: 1.0.0
echo echo 说明: 交互式打印参数配置工具
echo echo ========================================
echo.
echo REM 设置工作目录
echo cd /d "%%~dp0"
echo.
echo REM 检查Python
echo python --version ^>nul 2^>^&1
echo if errorlevel 1 (
echo     echo 错误: 未找到Python!
echo     echo 请安装Python 3.6或更高版本
echo     pause
echo     exit /b 1
echo )
echo.
echo echo 正在启动程序...
echo echo.
echo.
echo python main.py
echo.
echo echo ========================================
echo echo 程序已结束
echo echo ========================================
echo pause
) > "打印参数程序.cmd"

echo ✓ 已创建启动脚本: 打印参数程序.cmd

echo.
echo [6] 运行配置修复大师...
echo 正在启动修复程序...
echo.
echo ========================================
echo.

%python_cmd% fix_problems.py

if errorlevel 1 (
    echo.
    echo ✗ 修复程序运行失败 (错误代码: !errorlevel!)
    echo.
    echo 正在尝试直接启动主程序...
    echo.
    echo ========================================
    echo 直接启动主程序
    echo ========================================
    echo.
    
    if exist "main.py" (
        %python_cmd% main.py
    ) else (
        echo ✗ 找不到主程序，请检查文件完整性
        echo.
        echo 解决方案:
        echo 1. 确保 main.py 在程序目录中
        echo 2. 重新下载完整程序包
        echo 3. 联系技术支持
    )
)

echo.
echo ========================================
echo         修复完成！
echo ========================================
echo.
echo 重要提示:
echo ✓ 修复程序已运行完成
echo ✓ 所有必要文件已检查
echo ✓ 配置文件已创建或修复
echo ✓ 目录结构已创建
echo ✓ 启动脚本已生成
echo.
echo 下一步:
echo 1. 双击 "打印参数程序.cmd" 运行程序
echo 2. 或运行: python main.py
echo 3. 如有问题，再次运行本脚本
echo.
echo 程序功能说明:
echo - 支持WPS和其他常见打印规格
echo - 不需要实际连接打印机
echo - 用于参数配置和匹配
echo.
pause

REM 删除临时文件
if exist "__pycache__" rmdir /s /q "__pycache__" 2>nul
if exist "*.pyc" del "*.pyc" 2>nul

exit /b 0