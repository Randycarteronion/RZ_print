from dataclasses import dataclass, asdict

@dataclass
class PrintSpec:
    name: str
    width: int
    height: int
    orientation: str = "纵向"
    paper_type: str = "普通纸"
    resolution: str = "300dpi"

    def to_dict(self):
        return asdict(self)