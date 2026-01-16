#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
打印功能模块 - 支持文件选择和打印
"""

import os
import subprocess
from datetime import datetime

class Printer:
    def __init__(self):
        pass
    
    def print_with_wps(self, file_path, spec):
        """使用WPS打印文件"""
        print(f"\n准备打印: {os.path.basename(file_path)}")
        print(f"使用规格: {spec.name}")
        print("-" * 40)
        
        # 显示打印设置
        settings = self._generate_print_settings(spec)
        print("打印设置:")
        for key, value in settings.items():
            print(f"  {key}: {value}")
        
        print("\n请按以下步骤操作:")
        print("1. WPS将打开文件")
        print("2. 在打印对话框中手动设置上述参数")
        print("3. 点击打印")
        print("-" * 40)
        
        input("按回车键打开文件...")
        
        try:
            # 尝试用默认程序打开文件
            if os.name == 'nt':  # Windows
                os.startfile(file_path)
            elif os.name == 'darwin':  # macOS
                subprocess.Popen(['open', file_path])
            else:  # Linux
                subprocess.Popen(['xdg-open', file_path])
            
            print("✓ 正在打开文件...")
            return True
            
        except Exception as e:
            print(f"✗ 打开文件失败: {e}")
            print("请手动打开文件，并按上述设置打印参数")
            return False
    
    def _generate_print_settings(self, spec):
        """生成打印设置"""
        return {
            "纸张大小": f"自定义 {spec.width}mm × {spec.height}mm",
            "页边距": f"上{spec.margin_top}mm 下{spec.margin_bottom}mm 左{spec.margin_left}mm 右{spec.margin_right}mm",
            "方向": spec.orientation,
            "纸张类型": spec.paper_type,
            "打印质量": spec.resolution,
            "颜色模式": spec.color_mode,
            "单双面": spec.duplex
        }
    
    def save_print_config(self, file_path, spec):
        """保存打印配置"""
        from datetime import datetime
        
        config_file = f"data/print_config_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        # 确保目录存在
        os.makedirs(os.path.dirname(config_file), exist_ok=True)
        
        config = {
            "文件": file_path,
            "文件名": os.path.basename(file_path),
            "打印时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "打印规格": spec.name,
            "设置参数": self._generate_print_settings(spec)
        }
        
        try:
            with open(config_file, 'w', encoding='utf-8') as f:
                f.write("打印配置记录\n")
                f.write("=" * 60 + "\n")
                f.write(f"文件: {config['文件']}\n")
                f.write(f"打印时间: {config['打印时间']}\n")
                f.write(f"打印规格: {config['打印规格']}\n")
                f.write("\n打印设置:\n")
                for key, value in config['设置参数'].items():
                    f.write(f"  {key}: {value}\n")
            
            print(f"✓ 打印配置已保存到: {config_file}")
            return True
            
        except Exception as e:
            print(f"保存配置失败: {e}")
            return False