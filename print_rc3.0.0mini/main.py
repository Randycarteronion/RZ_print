#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import json
import time
import subprocess
from datetime import datetime
from dataclasses import dataclass, asdict, field
from typing import Dict, List

# ==========================================
# 1. 模型层 (Models - 结构体定义)
# ==========================================

@dataclass
class PrintSpec:
    """打印规格结构体"""
    name: str
    width: int
    height: int
    orientation: str = "纵向"
    margin_top: int = 10
    margin_bottom: int = 10
    margin_left: int = 10
    margin_right: int = 10

    def to_dict(self):
        return asdict(self)

@dataclass
class PrintRecord:
    """打印历史记录结构体"""
    file_path: str
    spec_name: str
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    status: str = "成功"

    def to_dict(self):
        return asdict(self)

# ==========================================
# 2. 持久层 (Storage - 结构化读写)
# ==========================================

class DataStorage:
    """负责将结构体对象存入或读取 JSON 文件"""
    def __init__(self, db_dir="db"):
        self.db_dir = db_dir
        self.spec_file = os.path.join(db_dir, "specs.json")
        self.log_file = os.path.join(db_dir, "history.json")
        
        if not os.path.exists(self.db_dir):
            os.makedirs(self.db_dir)

    def load_specs(self) -> Dict[str, PrintSpec]:
        """加载规格表，并转换为 PrintSpec 对象字典"""
        if not os.path.exists(self.spec_file):
            return {}
        try:
            with open(self.spec_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # 核心：将字典还原为对象
                return {k: PrintSpec(**v) for k, v in data.items()}
        except Exception as e:
            print(f"加载规格失败: {e}")
            return {}

    def save_specs(self, specs: Dict[str, PrintSpec]):
        """将 PrintSpec 对象字典持久化"""
        data = {k: v.to_dict() for k, v in specs.items()}
        with open(self.spec_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def add_log(self, record: PrintRecord):
        """追加一条打印记录"""
        logs = self.load_logs()
        logs.append(record)
        data = [v.to_dict() for v in logs]
        with open(self.log_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def load_logs(self) -> List[PrintRecord]:
        """加载所有历史记录对象"""
        if not os.path.exists(self.log_file):
            return []
        try:
            with open(self.log_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [PrintRecord(**v) for v in data]
        except Exception:
            return []

# ==========================================
# 3. 执行层 (Engine - 打印逻辑)
# ==========================================

class PrintEngine:
    @staticmethod
    def execute(file_path: str, spec: PrintSpec):
        """执行物理打印操作"""
        print(f"\n[任务] 正在处理: {os.path.basename(file_path)}")
        print(f"[规格] {spec.name} ({spec.width}x{spec.height}mm)")
        
        try:
            if os.name == 'nt':  # Windows
                os.startfile(file_path, 'print')
            else:  # Linux/macOS
                subprocess.run(['lp', file_path], check=True)
            return True
        except Exception as e:
            print(f"打印失败: {e}")
            return False

# ==========================================
# 4. 界面层 (UI - 交互逻辑)
# ==========================================

class PrintToolApp:
    def __init__(self):
        self.db = DataStorage()
        self.specs = self.db.load_specs()
        
        # 初始化默认数据
        if not self.specs:
            self.specs["1"] = PrintSpec(name="WPS小票", width=60, height=40)
            self.specs["2"] = PrintSpec(name="A4标准", width=210, height=297)
            self.db.save_specs(self.specs)

    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_menu(self):
        self.clear()
        print("="*55)
        print(f"   打印规格自动化工具 (结构化存储版)")
        print(f"   库文件位置: {os.path.abspath(self.db.db_dir)}")
        print("="*55)
        print("\n当前规格表 (已加载结构体):")
        for k, v in self.specs.items():
            print(f" [{k}] {v.name.ljust(12)} | 尺寸: {v.width}x{v.height}mm | 方向: {v.orientation}")
        
        print("\n操作菜单: [A]添加规格  [P]选择文件并打印  [H]查看历史  [Q]退出")
        print("-" * 55)

    def add_spec_flow(self):
        print("\n--- 添加新规格结构体 ---")
        try:
            name = input("规格名称: ")
            w = int(input("宽度(mm): "))
            h = int(input("高度(mm): "))
            orient = input("方向(纵向/横向, 默认纵向): ") or "纵向"
            
            new_id = str(max([int(k) for k in self.specs.keys()] or [0]) + 1)
            self.specs[new_id] = PrintSpec(name=name, width=w, height=h, orientation=orient)
            self.db.save_specs(self.specs)
            print(f"规格 '{name}' 已存入数据库。")
            time.sleep(1)
        except ValueError:
            print("输入错误：宽度和高度必须是数字。")
            time.sleep(2)

    def print_flow(self):
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk(); root.withdraw()
        
        f_path = filedialog.askopenfilename(title="请选择要打印的文件")
        if not f_path: return

        print(f"\n已选文件: {os.path.basename(f_path)}")
        sid = input("请输入对应的规格编号: ").strip()
        
        if sid in self.specs:
            spec = self.specs[sid]
            if PrintEngine.execute(f_path, spec):
                # 存储打印历史结构体
                log = PrintRecord(file_path=f_path, spec_name=spec.name)
                self.db.add_log(log)
                print("\n打印任务成功，记录已写入 history.json")
        else:
            print("无效的规格编号")
        
        input("\n按回车键返回菜单...")

    def show_history(self):
        logs = self.db.load_logs()
        print("\n--- 最近打印历史 ---")
        if not logs:
            print("暂无记录")
        for l in logs[-10:]: # 只显示最近10条
            print(f"[{l.timestamp}] {l.spec_name} | 文件: {os.path.basename(l.file_path)}")
        input("\n按回车键返回菜单...")

    def run(self):
        while True:
            self.show_menu()
            cmd = input("\n请选择操作: ").lower()
            if cmd == 'q': break
            elif cmd == 'a': self.add_spec_flow()
            elif cmd == 'p': self.print_flow()
            elif cmd == 'h': self.show_history()
            elif cmd in self.specs:
                # 快捷键支持：直接输入数字进入打印流程
                self.print_flow_direct(cmd)

    def print_flow_direct(self, sid):
        """直接指定 ID 的打印快捷流程"""
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk(); root.withdraw()
        f_path = filedialog.askopenfilename()
        if f_path and PrintEngine.execute(f_path, self.specs[sid]):
            self.db.add_log(PrintRecord(file_path=f_path, spec_name=self.specs[sid].name))
            print("打印完成")
            time.sleep(1)

# ==========================================
# 5. 程序入口
# ==========================================

if __name__ == "__main__":
    try:
        app = PrintToolApp()
        app.run()
    except Exception as e:
        print(f"程序崩溃: {e}")
        input("按回车退出...")