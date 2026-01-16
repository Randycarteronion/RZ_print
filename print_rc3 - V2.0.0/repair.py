#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import shutil
from datetime import datetime
from models import PrintSpec  # 确保 models.py 在同级目录

class AutoRepair:
    def __init__(self, db_dir="db"):
        self.db_dir = db_dir
        self.spec_file = os.path.join(db_dir, "specs.json")
        self.log_file = os.path.join(db_dir, "history.json")

    def log(self, message):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [修复工具] {message}")

    def backup_corrupted(self, file_path):
        if os.path.exists(file_path):
            bak_name = file_path + f".{int(datetime.now().timestamp())}.bak"
            shutil.move(file_path, bak_name)
            self.log(f"检测到损坏文件，已备份至: {bak_name}")

    def fix_specs(self):
        """修复规格配置文件"""
        self.log("正在检查规格配置 (specs.json)...")
        need_reset = False
        
        if not os.path.exists(self.spec_file):
            self.log("规格文件缺失。")
            need_reset = True
        else:
            try:
                with open(self.spec_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    # 验证每一个条目是否符合 PrintSpec 结构
                    for k, v in data.items():
                        PrintSpec(**v) 
                self.log("✓ 规格文件校验通过。")
            except Exception as e:
                self.log(f"规格文件已损坏: {e}")
                self.backup_corrupted(self.spec_file)
                need_reset = True

        if need_reset:
            default_specs = {
                "1": PrintSpec(name="默认小票", width=60, height=40).to_dict(),
                "2": PrintSpec(name="默认A4", width=210, height=297).to_dict()
            }
            with open(self.spec_file, 'w', encoding='utf-8') as f:
                json.dump(default_specs, f, ensure_ascii=False, indent=4)
            self.log("✓ 规格文件已初始化。")

    def fix_history(self):
        """修复历史记录文件"""
        self.log("正在检查历史记录 (history.json)...")
        if os.path.exists(self.log_file):
            try:
                with open(self.log_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    if not isinstance(data, list): raise ValueError("历史记录必须是列表格式")
                self.log("✓ 历史记录校验通过。")
            except Exception:
                self.log("历史记录损坏，正在重置...")
                self.backup_corrupted(self.log_file)
                with open(self.log_file, 'w', encoding='utf-8') as f:
                    json.dump([], f)
        else:
            with open(self.log_file, 'w', encoding='utf-8') as f:
                json.dump([], f)
            self.log("✓ 历史记录文件已创建。")

    def run_full_repair(self):
        print("="*40)
        print("   打印工具 - 自动修复程序")
        print("="*40)
        if not os.path.exists(self.db_dir):
            os.makedirs(self.db_dir)
            self.log(f"创建数据库目录: {self.db_dir}")
        
        self.fix_specs()
        self.fix_history()
        print("\n[结果] 所有组件检查完毕，环境已恢复正常。")
        print("="*40)

if __name__ == "__main__":
    repairer = AutoRepair()
    repairer.run_full_repair()
    input("\n按回车键退出修复工具...")