#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修复文件编码脚本
"""

import os
import glob

def fix_file_encoding(file_path):
    """修复文件编码"""
    try:
        # 尝试用不同编码读取文件
        encodings = ['utf-8', 'gbk', 'gb2312', 'gb18030', 'utf-8-sig']
        
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    content = f.read()
                
                # 用UTF-8保存文件
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                print(f"✓ {file_path} 编码修复为 UTF-8")
                return True
            except UnicodeDecodeError:
                continue
        
        print(f"✗ {file_path} 无法识别编码")
        return False
        
    except Exception as e:
        print(f"✗ {file_path} 修复失败: {e}")
        return False

def main():
    """主函数"""
    print("修复文件编码...")
    
    # 需要修复的文件
    files_to_fix = [
        "main.py",
        "run.cmd",
        "run_simple.cmd"
    ]
    
    # 查找所有Python文件和批处理文件
    python_files = glob.glob("*.py")
    batch_files = glob.glob("*.cmd") + glob.glob("*.bat")
    
    all_files = list(set(files_to_fix + python_files + batch_files))
    
    success_count = 0
    for file in all_files:
        if os.path.exists(file):
            if fix_file_encoding(file):
                success_count += 1
    
    print(f"\n修复完成: {success_count}/{len(all_files)} 个文件")
    
    # 创建新的批处理文件
    print("\n创建修复后的启动脚本...")
    
    simple_cmd = '''@echo off
chcp 936 >nul
title 打印参数程序
echo 启动中...
cd /d "%~dp0"
python main.py
pause
'''
    
    with open("start_fixed.cmd", "w", encoding="gbk") as f:
        f.write(simple_cmd)
    
    print("✓ 创建 start_fixed.cmd")
    print("\n请双击 start_fixed.cmd 运行程序")

if __name__ == "__main__":
    main()