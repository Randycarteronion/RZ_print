'''
Author: hpl404 Randycarteronion@users.noreply.github.com
Date: 2026-01-16 19:23:18
LastEditors: hpl404 Randycarteronion@users.noreply.github.com
LastEditTime: 2026-01-16 19:23:33
FilePath: \print_rc 2\fix_indentation.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修复缩进脚本 - 安全版本
"""

import os
import sys

def fix_indentation(file_path):
    """安全修复文件缩进"""
    print(f"修复文件: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 保存原始文件备份
        backup_file = file_path + '.backup'
        with open(backup_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ 已备份原文件到: {backup_file}")
        
        # 修复缩进：将制表符替换为4个空格
        fixed_content = content.replace('\t', '    ')
        
        # 写回文件
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(fixed_content)
        
        print(f"✓ {file_path} 修复完成（仅替换制表符）")
        return True
        
    except Exception as e:
        print(f"✗ {file_path} 修复失败: {e}")
        return False

def main():
    """主函数"""
    print("安全修复Python文件缩进...")
    print("注意：此脚本仅替换制表符为4个空格，不进行复杂的缩进计算")
    
    # 修复main.py
    if os.path.exists("main.py"):
        if fix_indentation("main.py"):
            print("\n修复成功！")
            print("建议使用以下命令检查语法：")
            print("  python -m py_compile main.py")
        else:
            print("\n修复失败，请手动检查文件")
    else:
        print("未找到main.py文件")
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()