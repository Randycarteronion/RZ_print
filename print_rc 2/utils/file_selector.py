#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件选择器模块
"""

import os

class FileSelector:
    def __init__(self):
        pass
    
    def select_file_gui(self):
        """使用GUI选择文件"""
        try:
            import tkinter as tk
            from tkinter import filedialog
            
            root = tk.Tk()
            root.withdraw()
            
            file_path = filedialog.askopenfilename(
                title="选择要打印的文件",
                filetypes=[
                    ("所有文件", "*.*"),
                    ("文档文件", "*.doc *.docx *.pdf *.txt"),
                    ("图片文件", "*.jpg *.jpeg *.png *.bmp"),
                    ("WPS文件", "*.wps *.et *.dps")
                ]
            )
            
            if file_path and os.path.exists(file_path):
                return file_path
            return None
            
        except ImportError:
            print("警告: tkinter不可用，使用命令行选择")
            return self.select_file_cli()
        except Exception as e:
            print(f"文件选择器错误: {e}")
            return self.select_file_cli()
    
    def select_file_cli(self):
        """使用命令行选择文件"""
        print("\n请选择要打印的文件:")
        print("1. 输入文件完整路径")
        print("2. 浏览当前目录")
        print("0. 取消")
        
        choice = input("请选择: ").strip()
        
        if choice == "1":
            file_path = input("\n请输入文件完整路径: ").strip()
            if os.path.exists(file_path):
                return file_path
            else:
                print(f"✗ 文件不存在: {file_path}")
                return None
                
        elif choice == "2":
            return self._browse_current_dir()
        else:
            return None
    
    def _browse_current_dir(self):
        """浏览当前目录"""
        files = []
        for file in os.listdir('.'):
            if os.path.isfile(file) and not file.startswith('.'):
                files.append(file)
        
        if not files:
            print("当前目录没有文件")
            return None
        
        print("\n当前目录文件:")
        for i, file in enumerate(files[:20], 1):
            print(f"{i}. {file}")
        
        if len(files) > 20:
            print(f"... 还有 {len(files) - 20} 个文件")
        
        try:
            choice = input("\n请输入文件编号: ").strip()
            if choice.isdigit():
                idx = int(choice) - 1
                if 0 <= idx < len(files):
                    return os.path.abspath(files[idx])
        except:
            pass
        
        print("无效选择")
        return None