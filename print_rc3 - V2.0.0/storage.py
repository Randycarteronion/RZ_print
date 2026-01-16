import json
import os
from typing import List, Dict
from models import PrintSpec, PrintRecord

class DataStorage:
    def __init__(self, base_path="db"):
        self.base_path = base_path
        self.spec_file = os.path.join(base_path, "specs.json")
        self.log_file = os.path.join(base_path, "history.json")
        
        if not os.path.exists(self.base_path):
            os.makedirs(self.base_path)

    # --- 规格管理 ---
    def load_specs(self) -> Dict[str, PrintSpec]:
        if not os.path.exists(self.spec_file):
            return {}
        try:
            with open(self.spec_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # 将字典转换回 PrintSpec 结构体对象
                return {k: PrintSpec(**v) for k, v in data.items()}
        except Exception:
            return {}

    def save_specs(self, specs: Dict[str, PrintSpec]):
        data = {k: v.to_dict() for k, v in specs.items()}
        with open(self.spec_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    # --- 日志记录管理 ---
    def add_log(self, record: PrintRecord):
        logs = self.load_logs()
        logs.append(record)
        
        data = [v.to_dict() for v in logs]
        with open(self.log_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def load_logs(self) -> List[PrintRecord]:
        if not os.path.exists(self.log_file):
            return []
        try:
            with open(self.log_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [PrintRecord(**v) for v in data]
        except Exception:
            return []