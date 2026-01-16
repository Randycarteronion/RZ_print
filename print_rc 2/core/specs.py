#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
规格定义模块
"""

class PrintSpecification:
    def __init__(self, width, height, name=None):
        self.width = width
        self.height = height
        self.name = name if name else f"{width}×{height}"
        self.margin_top = 10
        self.margin_bottom = 10
        self.margin_left = 10
        self.margin_right = 10
        self.orientation = "纵向"
        self.paper_type = "普通纸"
        self.resolution = "300dpi"
        self.color_mode = "彩色"
        self.duplex = "单面"

    def display(self):
        """显示规格详情"""
        print(f"\n{'='*60}")
        print(f"规格名称: {self.name}")
        print(f"尺寸: {self.width}mm × {self.height}mm")
        print(f"方向: {self.orientation}")
        print(f"纸张类型: {self.paper_type}")
        print(f"分辨率: {self.resolution}")
        print(f"颜色模式: {self.color_mode}")
        print(f"单双面: {self.duplex}")
        print(f"边距: 上{self.margin_top}mm, 下{self.margin_bottom}mm, "
              f"左{self.margin_left}mm, 右{self.margin_right}mm")
        print(f"{'='*60}")

    def to_dict(self):
        """转换为字典格式"""
        return {
            "name": self.name,
            "width": self.width,
            "height": self.height,
            "orientation": self.orientation,
            "paper_type": self.paper_type,
            "resolution": self.resolution,
            "color_mode": self.color_mode,
            "duplex": self.duplex,
            "margin_top": self.margin_top,
            "margin_bottom": self.margin_bottom,
            "margin_left": self.margin_left,
            "margin_right": self.margin_right
        }