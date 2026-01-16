#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
重新创建正确编码的批处理文件
"""

import os

def create_fixed_cmd_files():
    """创建修复后的CMD文件"""
    
    # 1. 主启动脚本
    start_cmd_content = '''@echo off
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
'''
    
    # 2. 修复工具
    fix_cmd_content = '''@echo off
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
'''
    
    # 3. 简单启动脚本
    simple_cmd_content = '''@echo off
cd /d "%~dp0"
python main.py
pause
'''
    
    try:
        # 保存为不同编码的文件
        print("创建修复后的批处理文件...")
        
        # 方法1: 保存为GBK编码（中文字符）
        with open("start_gbk.cmd", "w", encoding="gbk") as f:
            f.write(start_cmd_content)
        print("✓ 创建 start_gbk.cmd (GBK编码)")
        
        with open("fix_gbk.cmd", "w", encoding="gbk") as f:
            f.write(fix_cmd_content)
        print("✓ 创建 fix_gbk.cmd (GBK编码)")
        
        # 方法2: 保存为UTF-8 without BOM
        with open("start_utf8.cmd", "w", encoding="utf-8") as f:
            f.write(start_cmd_content)
        print("✓ 创建 start_utf8.cmd (UTF-8编码)")
        
        # 方法3: 保存为最简单的ANSI脚本
        with open("start_simple.cmd", "w") as f:
            f.write(simple_cmd_content)
        print("✓ 创建 start_simple.cmd (简单无中文)")
        
        # 方法4: 创建完全英文的脚本
        with open("start_english.cmd", "w") as f:
            f.write('''@echo off
cd /d "%~dp0"
python main.py
pause
''')
        print("✓ 创建 start_english.cmd (纯英文)")
        
        # 创建测试脚本
        test_cmd_content = '''@echo off
echo Testing encoding...
echo 中文测试
pause
'''
        
        with open("test_chinese.cmd", "w", encoding="gbk") as f:
            f.write(test_cmd_content)
        print("✓ 创建 test_chinese.cmd (编码测试)")
        
        print("\n修复完成！")
        print("请尝试运行以下文件：")
        print("1. start_simple.cmd - 最兼容")
        print("2. start_english.cmd - 英文界面")
        print("3. start_gbk.cmd - 中文GBK编码")
        print("\n运行 test_chinese.cmd 检查中文显示")
        
        return True
        
    except Exception as e:
        print(f"创建文件失败: {e}")
        return False

def main():
    """主函数"""
    print("批量创建修复后的CMD文件")
    print("=" * 50)
    
    if create_fixed_cmd_files():
        print("\n✓ 所有文件创建成功！")
        print("\n建议使用 Notepad++ 或 VSCode 编辑这些文件，")
        print("以确保使用正确的编码。")
        
        # 测试中文显示
        print("\n正在测试中文显示...")
        os.system("test_chinese.cmd")
    else:
        print("\n✗ 文件创建失败")

if __name__ == "__main__":
    main()