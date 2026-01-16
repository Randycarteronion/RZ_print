import os
import subprocess
import platform

class PrinterDriverEngine:
    """打印机硬件识别与驱动管理引擎"""
    
    def __init__(self):
        self.vendor_keywords = ["Gprinter", "佳博", "GP-", "Printer"]
        # 预设驱动下载库 (实际生产中可连接到官方云端)
        self.driver_database = {
            "GP-3120": "http://www.gprinter.com.cn/download/GP3120_Driver.zip",
            "GP-80": "http://www.gprinter.com.cn/download/GP80_Driver.zip",
            "Generic": "http://www.gprinter.com.cn/download/Gprinter_Universal.exe"
        }

    def get_connected_printers(self):
        """通过WMI查询已连接的打印机型号"""
        printers = []
        if platform.system() == "Windows":
            try:
                # 使用 wmic 获取打印机名称
                cmd = 'wmic printer get name'
                output = subprocess.check_output(cmd, shell=True).decode('gbk')
                lines = [line.strip() for line in output.split('\n') if line.strip()]
                printers = lines[1:]  # 跳过标题行 'Name'
            except Exception as e:
                print(f"[错误] 无法获取系统打印机列表: {e}")
        return printers

    def identify_gprinter(self):
        """识别已连接的佳博打印机"""
        all_printers = self.get_connected_printers()
        found = []
        for p in all_printers:
            if any(key.lower() in p.lower() for key in self.vendor_keywords):
                found.append(p)
        return found

    def download_driver(self, model_name):
        """根据型号执行驱动下载"""
        print(f"\n[驱动匹配] 正在匹配型号: {model_name}")
        
        # 匹配逻辑：优先匹配特定型号，否则使用通用驱动
        download_url = self.driver_database.get("Generic")
        for key in self.driver_database:
            if key in model_name:
                download_url = self.driver_database[key]
                break
        
        print(f"[执行] 发现对应驱动地址: {download_url}")
        print("[提示] 正在调用系统浏览器进行下载任务...")
        
        # 调用系统默认浏览器打开下载链接
        try:
            os.startfile(download_url)
            return True
        except Exception as e:
            print(f"[失败] 无法打开下载地址: {e}")
            return False