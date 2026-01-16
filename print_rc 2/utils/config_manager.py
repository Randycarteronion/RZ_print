#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置管理器
"""

import os
import json
from ..core.specs import PrintSpecification

class ConfigManager:
    def __init__(self, config_dir="data/configs"):
        self.config_dir = config_dir
        os.makedirs(config_dir, exist_ok=True)
        self.config_file = os.path.join(config_dir, "print_configs.json")
        self.saved_configs = {}
        self.load_configs()
    
    def load_configs(self):
        """加载已保存的配置"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    for key, config in data.items():
                        spec = PrintSpecification(
                            config["width"], 
                            config["height"], 
                            config["name"]
                        )
                        spec.margin_top = config.get("margin_top", 10)
                        spec.margin_bottom = config.get("margin_bottom", 10)
                        spec.margin_left = config.get("margin_left", 10)
                        spec.margin_right = config.get("margin_right", 10)
                        spec.orientation = config.get("orientation", "纵向")
                        spec.paper_type = config.get("paper_type", "普通纸")
                        spec.resolution = config.get("resolution", "300dpi")
                        spec.color_mode = config.get("color_mode", "彩色")
                        spec.duplex = config.get("duplex", "单面")
                        self.saved_configs[key] = spec
            except Exception as e:
                print(f"加载配置时出错: {e}")
                self._create_default_config()
    
    def _create_default_config(self):
        """创建默认配置"""
        default_config = {}
        self.saved_configs = {}
        self.save_configs()
    
    def save_configs(self):
        """保存配置到文件"""
        data = {}
        for key, spec in self.saved_configs.items():
            data[key] = spec.to_dict()
        
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存配置时出错: {e}")
            return False
    
    def save_config(self, key, spec):
        """保存单个配置"""
        self.saved_configs[key] = spec
        return self.save_configs()
    
    def delete_config(self, key):
        """删除配置"""
        if key in self.saved_configs:
            del self.saved_configs[key]
            return self.save_configs()
        return False
    
    def get_config(self, key):
        """获取配置"""
        return self.saved_configs.get(key)
    
    def list_configs(self):
        """列出所有配置"""
        return list(self.saved_configs.keys())