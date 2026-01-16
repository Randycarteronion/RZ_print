from dataclasses import dataclass, asdict, field
from datetime import datetime
from typing import Optional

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
    paper_type: str = "普通纸"
    
    def to_dict(self):
        return asdict(self)

@dataclass
class PrintRecord:
    """打印日志记录结构体"""
    file_path: str
    spec_name: str
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    status: str = "已发送"

    def to_dict(self):
        return asdict(self)