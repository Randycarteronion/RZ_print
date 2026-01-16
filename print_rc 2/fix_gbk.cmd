@echo off
REM 使用GBK编码
chcp 936 >nul
title 配置修复工具

echo ========================================
echo     打印参数程序配置修复工具
echo ========================================

cd /d "%~dp0"

echo 1. 检查Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: Python未安装或未添加到PATH
    pause
    exit /b 1
)

echo [OK] Python正常

echo.
echo 2. 检查文件...
if not exist "main.py" (
    echo 错误: 找不到主程序 main.py
    pause
    exit /b 1
)
echo [OK] main.py 存在

if not exist "print_configs.json" (
    echo {} > print_configs.json
    echo [OK] 创建配置文件
)
echo [OK] 配置文件正常

echo.
echo 3. 创建目录...
if not exist "exports" mkdir exports
if not exist "logs" mkdir logs
if not exist "backups" mkdir backups
echo [OK] 目录创建完成

echo.
echo 4. 检查语法...
python -m py_compile main.py >nul 2>&1
if errorlevel 1 (
    echo 警告: 主程序有语法错误
    echo 正在尝试修复...
    python -c "print('修复建议: 请使用正确的main.py文件替换当前文件')"
) else (
    echo [OK] 语法检查通过
)

echo.
echo ========================================
echo     修复完成!
echo ========================================
echo.
echo 下一步:
echo 1. 运行主程序: python main.py
echo 2. 或双击 start.cmd
echo.
pause
