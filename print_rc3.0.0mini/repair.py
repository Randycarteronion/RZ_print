import os
import json
from models import PrintSpec

def run_self_test():
    print("="*40)
    print("      正在启动程序自检...")
    print("="*40)
    
    config_file = "print_configs.json"
    
    # 检查并修复配置文件
    if not os.path.exists(config_file) or os.path.getsize(config_file) == 0:
        print("[自检] 配置文件缺失或损坏，正在恢复默认值...")
        default_specs = {
            "1": PrintSpec("WPS标准小票", 60, 40).to_dict(),
            "2": PrintSpec("常用收据", 70, 60).to_dict(),
            "3": PrintSpec("A4纵向", 210, 297).to_dict()
        }
        with open(config_file, "w", encoding="utf-8") as f:
            json.dump(default_specs, f, ensure_ascii=False, indent=4)
        print("[OK] 默认规格表已重建。")
    else:
        print("[OK] 环境配置检查通过。")
    print("="*40 + "\n")

if __name__ == "__main__":
    run_self_test()