'''
Author: hpl404 Randycarteronion@users.noreply.github.com
Date: 2026-01-16 19:06:11
LastEditors: hpl404 Randycarteronion@users.noreply.github.com
LastEditTime: 2026-01-16 19:06:28
FilePath: \print_rc 2\setup.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
项目初始化脚本
"""

import os
import sys

def setup_project():
    """设置项目"""
    print("正在初始化打印参数程序...")
    
    # 创建目录结构
    directories = [
        "data/configs",
        "core",
        "utils"
    ]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ 创建目录: {directory}")
        else:
            print(f"✓ 目录已存在: {directory}")
    
    # 创建__init__.py文件
    init_files = ["core/__init__.py", "utils/__init__.py"]
    
    for init_file in init_files:
        if not os.path.exists(init_file):
            with open(init_file, 'w') as f:
                f.write("# Package initialization\n")
            print(f"✓ 创建文件: {init_file}")
    
    print("\n✓ 项目初始化完成!")
    print("\n运行程序:")
    print("  1. 双击 run.cmd (Windows)")
    print("  2. 或运行: python main.py")
    
    input("\n按回车键启动程序...")
    
    # 启动主程序
    os.system("python main.py")

if __name__ == "__main__":
    setup_project()