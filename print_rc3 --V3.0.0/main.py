#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
打印参数快速匹配程序 - 完整版 V3.0
"""

import os
import sys
import time
import subprocess
from datetime import datetime

# 设置控制台编码（Windows）
if sys.platform == "win32":
    try:
        import ctypes
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
    except:
        pass

# 尝试导入自定义模块
try:
    # 尝试导入真正的模块
    from printer_manager import PrinterDriverEngine
    from simple_storage import SimpleDataStorage as DataStorage  # 使用新的简单存储
    MODULES_LOADED = True
    print("✅ 模块加载成功")
except ImportError as e:
    print(f"[警告] 无法导入模块: {e}")
    print("[提示] 创建简单存储模块...")
    MODULES_LOADED = False
    
    # 创建简单的虚拟类
    class PrinterDriverEngine:
        def __init__(self):
            pass
        def identify_gprinter(self):
            return ["虚拟打印机 (模拟模式)"]
        def download_driver(self):
            print("模拟下载驱动")
            return True
    
    # 即使导入失败，也创建一个简单的文件存储
    import json
    from datetime import datetime
    
    class DataStorage:
        def __init__(self):
            self.specs_file = "print_specs.json"
            self.history_file = "print_history.json"
            self._ensure_files()
        
        def _ensure_files(self):
            """确保文件存在"""
            if not os.path.exists(self.specs_file):
                default_specs = {
                    "1": {"name": "WPS标准小票", "w": 60, "h": 40},
                    "2": {"name": "常用收据", "w": 70, "h": 60},
                    "3": {"name": "A4标准", "w": 210, "h": 297}
                }
                self._save_json(self.specs_file, default_specs)
            
            if not os.path.exists(self.history_file):
                self._save_json(self.history_file, [])
        
        def _save_json(self, filename, data):
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                return True
            except Exception as e:
                print(f"保存文件失败 {filename}: {e}")
                return False
        
        def _load_json(self, filename, default=None):
            if default is None:
                default = {} if filename.endswith("specs.json") else []
            
            try:
                if os.path.exists(filename):
                    with open(filename, 'r', encoding='utf-8') as f:
                        return json.load(f)
            except Exception as e:
                print(f"加载文件失败 {filename}: {e}")
            
            return default
        
        def load_specs(self):
            return self._load_json(self.specs_file, {})
        
        def save_specs(self, specs):
            return self._save_json(self.specs_file, specs)
        
        def load_history(self):
            return self._load_json(self.history_file, [])
        
        def add_history(self, file_path, spec_name, status="成功"):
            history = self.load_history()
            history.append({
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "file": os.path.basename(file_path),
                "spec": spec_name,
                "status": status
            })
            
            if len(history) > 50:
                history = history[-50:]
            
            return self._save_json(self.history_file, history)

# 主程序类
class PrintAppV3:
    def __init__(self):
        self.hw_engine = PrinterDriverEngine()
        self.storage = DataStorage()  # 现在这个类总是有文件存储功能
        self.specs = self.storage.load_specs()
        
        # 如果没有加载到规格，初始化默认数据
        if not self.specs:
            print("[提示] 未找到保存的规格，正在初始化默认规格...")
            self.specs = {
                "1": {"name": "WPS标准小票", "w": 60, "h": 40},
                "2": {"name": "常用收据", "w": 70, "h": 60},
                "3": {"name": "A4标准", "w": 210, "h": 297},
                "4": {"name": "A4横向", "w": 297, "h": 210},
                "5": {"name": "A5纵向", "w": 148, "h": 210},
                "6": {"name": "标准小票", "w": 80, "h": 60},
                "7": {"name": "中等规格", "w": 100, "h": 70},
                "8": {"name": "大规格票据", "w": 120, "h": 80},
                "9": {"name": "A6卡片", "w": 105, "h": 148}
            }
            # 保存默认规格到文件
            self.storage.save_specs(self.specs)
    
    # ... 其余方法保持不变 ...

# 设置控制台编码（Windows）
if sys.platform == "win32":
    try:
        import ctypes
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
    except:
        pass

# 尝试导入自定义模块
try:
    from printer_manager import PrinterDriverEngine
    from storage import DataStorage
    MODULES_LOADED = True
except ImportError as e:
    print(f"[警告] 无法导入模块: {e}")
    print("[提示] 请确保 printer_manager.py 和 storage.py 在同一目录下")
    MODULES_LOADED = False
    
    # 创建简单的虚拟类
    class PrinterDriverEngine:
        def __init__(self):
            pass
        def identify_gprinter(self):
            return ["虚拟打印机 (模拟模式)"]
        def download_driver(self):
            print("模拟下载驱动")
            return True
    
    class DataStorage:
        def __init__(self):
            self.specs = {}
            self.history = []
        def load_specs(self):
            return self.specs if hasattr(self, 'specs') else {}
        def save_specs(self, specs):
            self.specs = specs
            return True
        def load_history(self):
            return self.history
        def add_history(self, file_path, spec_name, status="成功"):
            self.history.append({
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "file": os.path.basename(file_path),
                "spec": spec_name,
                "status": status
            })
            return True

class PrintAppV3:
    def __init__(self):
        self.hw_engine = PrinterDriverEngine()
        self.storage = DataStorage()
        self.specs = self.storage.load_specs()
        
        # 初始化默认数据
        if not self.specs:
            self.specs = {
                "1": {"name": "WPS标准小票", "w": 60, "h": 40},
                "2": {"name": "常用收据", "w": 70, "h": 60},
                "3": {"name": "A4标准", "w": 210, "h": 297},
                "4": {"name": "A4横向", "w": 297, "h": 210},
                "5": {"name": "A5纵向", "w": 148, "h": 210},
                "6": {"name": "标准小票", "w": 80, "h": 60},
                "7": {"name": "中等规格", "w": 100, "h": 70},
                "8": {"name": "大规格票据", "w": 120, "h": 80},
                "9": {"name": "A6卡片", "w": 105, "h": 148}
            }
            self.storage.save_specs(self.specs)

    def self_test(self):
        """开机硬件与驱动自检"""
        print("-" * 50)
        print("正在执行开机环境自检...")
        print(f"模块状态: {'正常' if MODULES_LOADED else '模拟模式'}")
        
        try:
            printers = self.hw_engine.identify_gprinter()
            if not printers or "虚拟" in printers[0] or "模拟" in printers[0]:
                print("[提示] 未检测到真实打印机驱动")
                choice = input("是否前往下载佳博驱动? (y/n): ")
                if choice.lower() == 'y':
                    self.hw_engine.download_driver()
            else:
                print(f"[正常] 检测到已连接设备: {printers[0]}")
        except Exception as e:
            print(f"[警告] 硬件检测出错: {e}")
        
        print("-" * 50)
        time.sleep(1)

    def show_menu(self):
        """显示主菜单"""
        os.system('cls' if os.name == 'nt' else 'clear')
        print("="*60)
        print("      打印参数快速匹配与驱动管理系统 V3.0")
        print(f"      时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*60)
        
        print("\n 当前预设规格:")
        for k in sorted(self.specs.keys(), key=lambda x: int(x) if x.isdigit() else 999):
            v = self.specs[k]
            print(f"  [{k}] {v['name']:15} ({v['w']}×{v['h']}mm)")
        
        print("\n 功能菜单:")
        print("  [A] 添加新规格")
        print("  [D] 删除规格")
        print("  [P] 选择文件打印")
        print("  [H] 查看打印历史")
        print("  [T] 硬件重检")
        print("  [C] 清除历史记录")
        print("  [Q] 退出程序")
        print("-" * 60)

    def run(self):
        """运行主程序"""
        print("正在启动打印管理系统...")
        time.sleep(0.5)
        self.self_test()
        
        while True:
            self.show_menu()
            
            try:
                choice = input("\n 请选择操作: ").upper().strip()
                
                if choice == 'Q':
                    print("\n 感谢使用，再见!")
                    break
                    
                elif choice == 'T':
                    self.self_test()
                    input("检测完成，按回车继续...")
                    
                elif choice == 'A':
                    self.add_spec()
                    
                elif choice == 'D':
                    self.delete_spec()
                    
                elif choice == 'P':
                    self.print_file()
                    
                elif choice == 'H':
                    self.show_history()
                    
                elif choice == 'C':
                    self.clear_history()
                    
                elif choice in self.specs:
                    print(f"\n 已选择规格: {self.specs[choice]['name']}")
                    action = input("是否打印文件? (y/n): ")
                    if action.lower() == 'y':
                        self.print_file(choice)
                    else:
                        input("\n 按回车返回...")
                    
                else:
                    print("无效选择!")
                    time.sleep(1)
                    
            except KeyboardInterrupt:
                print("\n \n ⚠️  操作取消")
                continue
            except Exception as e:
                print(f"\n 发生错误: {e}")
                import traceback
                traceback.print_exc()
                input("按回车键继续...")

    def add_spec(self):
        """添加新规格"""
        print("\n 添加新规格")
        print("-" * 40)
        
        try:
            spec_id = input("规格编号 (如: 10): ").strip()
            if spec_id in self.specs:
                overwrite = input(f"编号 {spec_id} 已存在，是否覆盖? (y/n): ").lower()
                if overwrite != 'y':
                    print("操作取消")
                    input("\n 按回车键继续...")
                    return
            
            name = input("规格名称: ").strip()
            if not name:
                print("规格名称不能为空!")
                input("\n 按回车键继续...")
                return
                
            width = int(input("宽度(mm): ").strip())
            height = int(input("高度(mm): ").strip())
            
            if width <= 0 or height <= 0:
                print("宽度和高度必须大于0!")
                input("\n 按回车键继续...")
                return
            
            self.specs[spec_id] = {"name": name, "w": width, "h": height}
            
            if self.storage.save_specs(self.specs):
                print(f"规格 '{name}' 添加成功!")
            else:
                print("保存失败!")
                
        except ValueError:
            print("输入错误: 宽度和高度必须是数字!")
        except Exception as e:
            print(f"添加规格失败: {e}")
        
        input("\n 按回车键继续...")

    def delete_spec(self):
        """删除规格"""
        if not self.specs:
            print("没有可删除的规格")
            input("\n 按回车键继续...")
            return
        
        print("\n  删除规格")
        print("当前规格:")
        for k, v in self.specs.items():
            print(f"  [{k}] {v['name']}")
        
        spec_id = input("\n 输入要删除的规格编号: ").strip()
        
        if spec_id in self.specs:
            spec_name = self.specs[spec_id]['name']
            del self.specs[spec_id]
            
            if self.storage.save_specs(self.specs):
                print(f"规格 '{spec_name}' 删除成功!")
            else:
                print("保存失败!")
        else:
            print("规格不存在!")
        
        input("\n  按回车键继续...")

    def print_file(self, spec_id=None):
        """选择文件并打印"""
        if not spec_id:
            print("\n  请先选择规格:")
            for k, v in self.specs.items():
                print(f"  [{k}] {v['name']}")
            spec_id = input("\n 选择规格编号: ").strip()
        
        if spec_id not in self.specs:
            print("无效的规格编号!")
            input("\n 按回车键继续...")
            return
        
        spec = self.specs[spec_id]
        print(f"\n 选中的规格: {spec['name']} ({spec['w']}×{spec['h']}mm)")
        
        # 获取文件路径
        print("\n 选择文件方式:")
        print("1. 输入文件路径")
        print("2. 拖拽文件到窗口")
        print("3. 使用文件选择器 (需要 tkinter)")
        
        file_method = input("请选择 (1/2/3): ").strip()
        file_path = None
        
        if file_method == "1":
            file_path = input("请输入文件完整路径: ").strip('"').strip()
        elif file_method == "2":
            file_path = input("请拖拽文件到窗口，然后按回车: ").strip('"').strip()
        elif file_method == "3":
            try:
                import tkinter as tk
                from tkinter import filedialog
                
                root = tk.Tk()
                root.withdraw()
                root.attributes('-topmost', True)
                
                file_path = filedialog.askopenfilename(
                    title=f"选择要打印的文件 - {spec['name']}",
                    filetypes=[
                        ("所有文件", "*.*"),
                        ("文档文件", "*.doc;*.docx;*.pdf;*.txt;*.rtf"),
                        ("图片文件", "*.jpg;*.jpeg;*.png;*.bmp;*.gif"),
                        ("WPS文件", "*.wps;*.et;*.dps"),
                        ("表格文件", "*.xls;*.xlsx;*.csv")
                    ]
                )
            except ImportError:
                print("tkinter 不可用，请使用其他方式")
                file_path = input("请输入文件完整路径: ").strip('"').strip()
        else:
            print("无效选择!")
            input("\n 按回车键继续...")
            return
        
        if not file_path or not os.path.exists(file_path):
            print("文件不存在!")
            input("\n 按回车键继续...")
            return
        
        print(f"\n 文件: {os.path.basename(file_path)}")
        print("🎯 打印设置:")
        print(f"  纸张大小: 自定义 {spec['w']}mm × {spec['h']}mm")
        print(f"  建议设置打印机为自定义纸张大小")
        
        confirm = input("\n 是否确认打印? (y/n): ").lower().strip()
        
        if confirm != 'y':
            print("打印已取消")
            input("\n 按回车键继续...")
            return
        
        # 执行打印
        try:
            print(" 正在发送打印任务...")
            
            # 记录打印历史
            self.storage.add_history(file_path, spec['name'])
            
            # 使用系统默认程序打开文件
            if os.name == 'nt':
                # Windows
                os.startfile(file_path, 'print')
                print("打印任务已发送到系统打印机!")
                print("提示: 请在打印机对话框中确认打印参数")
            elif os.name == 'posix':
                # Linux/macOS
                subprocess.run(['lp', file_path], check=False)
                print("打印任务已发送!")
            else:
                print("无法自动打印，请手动打开文件打印")
                
        except Exception as e:
            print(f"打印失败: {e}")
            self.storage.add_history(file_path, spec['name'], "失败")
        
        input("\n 按回车键继续...")

    def show_history(self):
        """显示打印历史"""
        print("\n 打印历史记录:")
        print("-" * 60)
        
        try:
            history = self.storage.load_history()
            if history:
                # 显示最近的记录
                for i, record in enumerate(reversed(history[-20:]), 1):
                    status_icon = "ok" if record.get('status') == '成功' else "failed"
                    time_str = record.get('time', '未知时间')
                    file_name = record.get('file', '未知文件')
                    spec_name = record.get('spec', '未知规格')
                    print(f"{i:3}. {time_str}")
                    print(f"    文件: {file_name}")
                    print(f"    规格: {spec_name} {status_icon}")
                    print()
            else:
                print("暂无打印记录")
        except Exception as e:
            print(f"读取历史记录失败: {e}")
        
        print(f"共 {len(history) if 'history' in locals() else 0} 条记录")
        print("-" * 60)
        input("\n 按回车键继续...")

    def clear_history(self):
        """清除历史记录"""
        confirm = input("确定要清除所有打印历史记录吗? (y/n): ").lower().strip()
        if confirm == 'y':
            try:
                # 创建一个空的历史记录
                if hasattr(self.storage, 'save_history'):
                    if self.storage.save_history([]):
                        print("历史记录已清除!")
                    else:
                        print("清除失败!")
                else:
                    self.storage.history = []
                    print("历史记录已清除 (模拟模式)!")
            except Exception as e:
                print(f"清除历史记录失败: {e}")
        else:
            print("操作取消")
        
        input("\n 按回车键继续...")

def main():
    """程序主入口"""
    try:
        # 显示欢迎信息
        os.system('cls' if os.name == 'nt' else 'clear')
        print("="*60)
        print("      打印参数快速匹配与驱动管理系统")
        print("      版本: 3.0")
        print("="*60)
        print("\n 正在初始化系统...")
        time.sleep(0.5)
        
        # 运行程序
        app = PrintAppV3()
        app.run()
        
    except KeyboardInterrupt:
        print("\n \n 程序被用户中断")
    except Exception as e:
        print(f"\n 程序运行出错: {e}")
        import traceback
        traceback.print_exc()
        input("\n 按回车键退出...")

if __name__ == "__main__":
    main()