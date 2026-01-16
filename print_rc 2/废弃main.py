#？

# #!/usr/bin/env python3
# # -*- coding: utf-8 -*-
# """
# 打印参数快速匹配程序 - 修复版
# 不需要连接打印机
# """

# import sys
# import json
# import os
# from datetime import datetime

# class PrintSpecification:
#     def __init__(self, width, height, name=None):
#         self.width = width
#         self.height = height
#         self.name = name if name else f"{width}×{height}"
#         self.margin_top = 10
#         self.margin_bottom = 10
#         self.margin_left = 10
#         self.margin_right = 10
#         self.orientation = "纵向"
#         self.paper_type = "普通纸"
#         self.resolution = "300dpi"
#         self.color_mode = "彩色"
#         self.duplex = "单面"

#     def display(self):
#         """显示规格详情"""
#         print(f"\n{'='*60}")
#         print(f"规格名称: {self.name}")
#         print(f"尺寸: {self.width}mm × {self.height}mm")
#         print(f"方向: {self.orientation}")
#         print(f"纸张类型: {self.paper_type}")
#         print(f"分辨率: {self.resolution}")
#         print(f"颜色模式: {self.color_mode}")
#         print(f"单双面: {self.duplex}")
#         print(f"边距: 上{self.margin_top}mm, 下{self.margin_bottom}mm, "
#               f"左{self.margin_left}mm, 右{self.margin_right}mm")
#         print(f"{'='*60}")

#     def to_dict(self):
#         """转换为字典格式"""
#         return {
#             "name": self.name,
#             "width": self.width,
#             "height": self.height,
#             "orientation": self.orientation,
#             "paper_type": self.paper_type,
#             "resolution": self.resolution,
#             "color_mode": self.color_mode,
#             "duplex": self.duplex,
#             "margin_top": self.margin_top,
#             "margin_bottom": self.margin_bottom,
#             "margin_left": self.margin_left,
#             "margin_right": self.margin_right
#         }


# class PrintParameterMatcher:
#     def __init__(self):
#         # 预设常用打印规格
#         self.presets = {
#             "1": PrintSpecification(60, 40, "WPS标准小票"),
#             "2": PrintSpecification(70, 60, "常用收据"),
#             "3": PrintSpecification(80, 60, "标准小票"),
#             "4": PrintSpecification(100, 70, "中等规格"),
#             "5": PrintSpecification(120, 80, "大规格票据"),
#             "6": PrintSpecification(210, 297, "A4纵向"),
#             "7": PrintSpecification(297, 210, "A4横向"),
#             "8": PrintSpecification(148, 210, "A5纵向"),
#             "9": PrintSpecification(105, 148, "A6卡片")
#         }
        
#         # 纸张类型选项
#         self.paper_types = ["普通纸", "照片纸", "信封", "标签纸", "卡片纸", "透明胶片", "再生纸"]
        
#         # 分辨率选项
#         self.resolutions = ["300dpi", "600dpi", "1200dpi", "2400dpi"]
        
#         # 颜色模式选项
#         self.color_modes = ["彩色", "灰度", "黑白"]
        
#         # 用户保存的配置
#         self.saved_configs = {}
#         self.load_configs()
        
#     def load_configs(self):
#         """加载已保存的配置"""
#         config_file = "print_configs.json"
#         if os.path.exists(config_file):
#             try:
#                 with open(config_file, 'r', encoding='utf-8') as f:
#                     data = json.load(f)
#                     for key, config in data.items():
#                         spec = PrintSpecification(
#                             config["width"], 
#                             config["height"], 
#                             config["name"]
#                         )
#                         spec.margin_top = config.get("margin_top", 10)
#                         spec.margin_bottom = config.get("margin_bottom", 10)
#                         spec.margin_left = config.get("margin_left", 10)
#                         spec.margin_right = config.get("margin_right", 10)
#                         spec.orientation = config.get("orientation", "纵向")
#                         spec.paper_type = config.get("paper_type", "普通纸")
#                         spec.resolution = config.get("resolution", "300dpi")
#                         spec.color_mode = config.get("color_mode", "彩色")
#                         spec.duplex = config.get("duplex", "单面")
#                         self.saved_configs[key] = spec
#             except Exception as e:
#                 print(f"加载配置时出错: {e}")
#                 # 如果配置文件损坏，创建新的空文件
#                 with open(config_file, 'w', encoding='utf-8') as f:
#                     json.dump({}, f, ensure_ascii=False, indent=2)
    
#     def save_configs(self):
#         """保存配置到文件"""
#         config_file = "print_configs.json"
#         data = {}
#         for key, spec in self.saved_configs.items():
#             data[key] = spec.to_dict()
        
#         try:
#             with open(config_file, 'w', encoding='utf-8') as f:
#                 json.dump(data, f, ensure_ascii=False, indent=2)
#             print(f"\n配置已保存到 {config_file}")
#         except Exception as e:
#             print(f"保存配置时出错: {e}")
    
#     def clear_screen(self):
#         """清屏函数"""
#         os.system('cls' if os.name == 'nt' else 'clear')
    
#     def show_welcome(self):
#         """显示欢迎信息"""
#         self.clear_screen()
#         print("="*60)
#         print("交互式打印参数快速匹配程序")
#         print("="*60)
#         print("说明: 本程序用于快速匹配和调整打印参数")
#         print("      不需要实际连接打印机")
#         print("="*60)
    
#     def display_presets(self):
#         """显示预设规格列表"""
#         print("\n预设打印规格:")
#         print("-" * 40)
#         for key, spec in self.presets.items():
#             print(f"{key}. {spec.name} ({spec.width}mm × {spec.height}mm)")
#         print("-" * 40)
#         print("10. 自定义尺寸")
#         print("11. 查看/加载已保存的配置")
#         print("0. 退出程序")
#         print("-" * 40)
    
#     def display_saved_configs(self):
#         """显示已保存的配置"""
#         if not self.saved_configs:
#             print("\n暂无已保存的配置。")
#             return None
        
#         print("\n已保存的配置:")
#         print("-" * 40)
#         for key, spec in self.saved_configs.items():
#             print(f"{key}. {spec.name} ({spec.width}mm × {spec.height}mm)")
#         print("-" * 40)
        
#         choice = input("选择要加载的配置编号(输入0返回): ")
#         return choice
    
#     def create_custom_spec(self):
#         """创建自定义规格"""
#         print("\n创建自定义打印规格")
#         print("-" * 40)
        
#         try:
#             name = input("请输入规格名称(例如: 我的票据): ").strip()
#             if not name:
#                 name = "自定义规格"
            
#             width = int(input("请输入宽度(mm): "))
#             height = int(input("请输入高度(mm): "))
            
#             if width <= 0 or height <= 0:
#                 print("错误: 尺寸必须为正数!")
#                 return None
                
#             spec = PrintSpecification(width, height, name)
#             print(f"\n已创建自定义规格: {name} ({width}mm × {height}mm)")
#             return spec
            
#         except ValueError:
#             print("错误: 请输入有效的数字!")
#             return None
#         except KeyboardInterrupt:
#             print("\n操作取消")
#             return None
    
#     def adjust_parameters(self, spec):
#         """调整打印参数"""
#         while True:
#             spec.display()
            
#             print("\n调整选项:")
#             print("1. 调整边距")
#             print("2. 调整打印方向")
#             print("3. 调整纸张类型")
#             print("4. 调整分辨率")
#             print("5. 调整颜色模式")
#             print("6. 调整单双面打印")
#             print("7. 保存此配置")
#             print("8. 完成调整")
#             print("0. 取消并返回主菜单")
            
#             choice = input("\n请选择操作: ")
            
#             if choice == "1":
#                 self.adjust_margins(spec)
#             elif choice == "2":
#                 self.adjust_orientation(spec)
#             elif choice == "3":
#                 self.adjust_paper_type(spec)
#             elif choice == "4":
#                 self.adjust_resolution(spec)
#             elif choice == "5":
#                 self.adjust_color_mode(spec)
#             elif choice == "6":
#                 self.adjust_duplex(spec)
#             elif choice == "7":
#                 self.save_current_config(spec)
#             elif choice == "8":
#                 return spec
#             elif choice == "0":
#                 return None
#             else:
#                 print("无效选择，请重试。")
    
#     def adjust_margins(self, spec):
#         """调整边距"""
#         print("\n调整边距 (单位: mm)")
#         print("当前值:")
#         print(f"  上边距: {spec.margin_top}mm")
#         print(f"  下边距: {spec.margin_bottom}mm")
#         print(f"  左边距: {spec.margin_left}mm")
#         print(f"  右边距: {spec.margin_right}mm")
        
#         try:
#             top = input(f"请输入上边距 (当前: {spec.margin_top}mm, 直接回车保持当前): ")
#             if top.strip():
#                 spec.margin_top = int(top)
            
#             bottom = input(f"请输入下边距 (当前: {spec.margin_bottom}mm, 直接回车保持当前): ")
#             if bottom.strip():
#                 spec.margin_bottom = int(bottom)
            
#             left = input(f"请输入左边距 (当前: {spec.margin_left}mm, 直接回车保持当前): ")
#             if left.strip():
#                 spec.margin_left = int(left)
            
#             right = input(f"请输入右边距 (当前: {spec.margin_right}mm, 直接回车保持当前): ")
#             if right.strip():
#                 spec.margin_right = int(right)
                
#             print("边距已更新!")
            
#         except ValueError:
#             print("错误: 请输入有效的数字!")
    
#     def adjust_orientation(self, spec):
#         """调整打印方向"""
#         print(f"\n当前方向: {spec.orientation}")
#         print("1. 纵向")
#         print("2. 横向")
        
#         choice = input("请选择方向: ")
#         if choice == "1":
#             spec.orientation = "纵向"
#             print("已设置为纵向")
#         elif choice == "2":
#             spec.orientation = "横向"
#             print("已设置为横向")
#         else:
#             print("保持当前方向不变")
    
#     def adjust_paper_type(self, spec):
#         """调整纸张类型"""
#         print(f"\n当前纸张类型: {spec.paper_type}")
#         print("可选的纸张类型:")
#         for i, paper_type in enumerate(self.paper_types, 1):
#             print(f"{i}. {paper_type}")
        
#         try:
#             choice = input("请选择纸张类型编号(直接回车保持当前): ")
#             if choice.strip() and choice.isdigit():
#                 choice_num = int(choice)
#                 if 1 <= choice_num <= len(self.paper_types):
#                     spec.paper_type = self.paper_types[choice_num-1]
#                     print(f"纸张类型已更新为: {self.paper_types[choice_num-1]}")
#                 else:
#                     print("无效选择，保持当前类型不变。")
#             else:
#                 print("保持当前类型不变。")
#         except ValueError:
#             print("无效输入，保持当前类型不变。")
    
#     def adjust_resolution(self, spec):
#         """调整分辨率"""
#         print(f"\n当前分辨率: {spec.resolution}")
#         print("可选的分辨率:")
#         for i, resolution in enumerate(self.resolutions, 1):
#             print(f"{i}. {resolution}")
        
#         try:
#             choice = input("请选择分辨率编号(直接回车保持当前): ")
#             if choice.strip() and choice.isdigit():
#                 choice_num = int(choice)
#                 if 1 <= choice_num <= len(self.resolutions):
#                     spec.resolution = self.resolutions[choice_num-1]
#                     print(f"分辨率已更新为: {self.resolutions[choice_num-1]}")
#                 else:
#                     print("无效选择，保持当前分辨率不变。")
#             else:
#                 print("保持当前分辨率不变。")
#         except ValueError:
#             print("无效输入，保持当前分辨率不变。")
    
#     def adjust_color_mode(self, spec):
#         """调整颜色模式"""
#         print(f"\n当前颜色模式: {spec.color_mode}")
#         print("可选的颜色模式:")
#         for i, color_mode in enumerate(self.color_modes, 1):
#             print(f"{i}. {color_mode}")
        
#         try:
#             choice = input("请选择颜色模式编号(直接回车保持当前): ")
#             if choice.strip() and choice.isdigit():
#                 choice_num = int(choice)
#                 if 1 <= choice_num <= len(self.color_modes):
#                     spec.color_mode = self.color_modes[choice_num-1]
#                     print(f"颜色模式已更新为: {self.color_modes[choice_num-1]}")
#                 else:
#                     print("无效选择，保持当前模式不变。")
#             else:
#                 print("保持当前模式不变。")
#         except ValueError:
#             print("无效输入，保持当前模式不变。")
    
#     def adjust_duplex(self, spec):
#         """调整单双面打印"""
#         print(f"\n当前单双面设置: {spec.duplex}")
#         print("1. 单面打印")
#         print("2. 双面打印")
        
#         choice = input("请选择单双面设置(直接回车保持当前): ")
#         if choice == "1":
#             spec.duplex = "单面"
#             print("已设置为单面打印")
#         elif choice == "2":
#             spec.duplex = "双面"
#             print("已设置为双面打印")
#         else:
#             print("保持当前设置不变")
    
#     def save_current_config(self, spec):
#         """保存当前配置"""
#         print(f"\n保存配置: {spec.name}")
#         key = input("请输入保存的配置编号/名称 (例如: my_receipt): ").strip()
        
#         if key:
#             self.saved_configs[key] = spec
#             self.save_configs()
#         else:
#             print("配置编号不能为空!")
    
#     def print_summary(self, spec):
#         """打印最终配置摘要"""
#         self.clear_screen()
#         print("\n" + "="*60)
#         print("打印参数配置完成!")
#         print("="*60)
#         spec.display()
        
#         # 生成配置代码
#         print("\n配置代码 (可用于编程):")
#         print("-"*40)
#         config_code = f"""
# # 打印配置: {spec.name}
# print_config = {{
#     "name": "{spec.name}",
#     "width": {spec.width},
#     "height": {spec.height},
#     "orientation": "{spec.orientation}",
#     "paper_type": "{spec.paper_type}",
#     "resolution": "{spec.resolution}",
#     "color_mode": "{spec.color_mode}",
#     "duplex": "{spec.duplex}",
#     "margins": {{
#         "top": {spec.margin_top},
#         "bottom": {spec.margin_bottom},
#         "left": {spec.margin_left},
#         "right": {spec.margin_right}
#     }}
# }}
# """
#         print(config_code)
#         print("-"*40)
        
#         # 保存到文件选项
#         save_to_file = input("\n是否将配置保存到文件? (y/n): ").lower()
#         if save_to_file == 'y':
#             filename = f"print_config_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
#             try:
#                 with open(filename, 'w', encoding='utf-8') as f:
#                     f.write(f"打印配置: {spec.name}\n")
#                     f.write(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
#                     f.write("="*60 + "\n")
#                     f.write(f"尺寸: {spec.width}mm × {spec.height}mm\n")
#                     f.write(f"方向: {spec.orientation}\n")
#                     f.write(f"纸张类型: {spec.paper_type}\n")
#                     f.write(f"分辨率: {spec.resolution}\n")
#                     f.write(f"颜色模式: {spec.color_mode}\n")
#                     f.write(f"单双面: {spec.duplex}\n")
#                     f.write(f"边距: 上{spec.margin_top}mm, 下{spec.margin_bottom}mm, "
#                            f"左{spec.margin_left}mm, 右{spec.margin_right}mm\n")
#                 print(f"配置已保存到文件: {filename}")
#             except Exception as e:
#                 print(f"保存文件时出错: {e}")
        
#         input("\n按回车键返回主菜单...")
    
#     def run(self):
#         """运行主程序"""
#         self.show_welcome()
        
#         while True:
#             print("\n主菜单")
#             self.display_presets()
            
#             try:
#                 choice = input("\n请选择规格编号: ").strip()
                
#                 if choice == "0":
#                     print("\n感谢使用，再见!")
#                     break
                
#                 elif choice == "10":
#                     spec = self.create_custom_spec()
#                     if spec:
#                         adjusted_spec = self.adjust_parameters(spec)
#                         if adjusted_spec:
#                             self.print_summary(adjusted_spec)
                
#                 elif choice == "11":
#                     saved_choice = self.display_saved_configs()
#                     if saved_choice and saved_choice != "0":
#                         if saved_choice in self.saved_configs:
#                             spec = self.saved_configs[saved_choice]
#                             print(f"\n已加载配置: {spec.name}")
#                             adjusted_spec = self.adjust_parameters(spec)
#                             if adjusted_spec:
#                                 self.print_summary(adjusted_spec)
#                         else:
#                             print("无效的配置编号!")
                
#                 elif choice in self.presets:
#                     spec = self.presets[choice]
#                     print(f"\n已选择: {spec.name}")
#                     adjusted_spec = self.adjust_parameters(spec)
#                     if adjusted_spec:
#                         self.print_summary(adjusted_spec)
                
#                 else:
#                     print("无效选择，请重试。")
#                     continue
                
#                 # 询问是否继续
#                 continue_choice = input("\n是否继续配置其他规格? (y/n): ").lower()
#                 if continue_choice != 'y':
#                     print("\n感谢使用，再见!")
#                     break
                
#                 self.clear_screen()
#                 print("="*60)
#                 print("交互式打印参数快速匹配程序")
#                 print("="*60)
                
#             except KeyboardInterrupt:
#                 print("\n\n操作取消")
#                 continue
#             except Exception as e:
#                 print(f"\n发生错误: {e}")
#                 print("程序将继续运行...")
#                 input("按回车键继续...")
#                 self.clear_screen()
#                 self.show_welcome()


# def main():
#     """主函数"""
#     try:
# # 检查Python版本
#？
# #!/usr/bin/env python3
# """
# 交互式打印参数快速匹配程序
# 支持WPS和其他常见打印规格
# """

# import json
# import os
# import sys
# from datetime import datetime


# class PrintSpecification:
#     """打印规格类"""
#     def __init__(self, width, height, name=None):
#         self.width = width
#         self.height = height
#         self.name = name if name else f"{width}×{height}"
#         self.margin_top = 10
#         self.margin_bottom = 10
#         self.margin_left = 10
#         self.margin_right = 10
#         self.orientation = "纵向"
#         self.paper_type = "普通纸"
#         self.resolution = "300dpi"
#         self.color_mode = "彩色"
#         self.duplex = "单面"
    
#     def display(self):
#         """显示规格详情"""
#         print(f"\n规格: {self.name}")
#         print(f"尺寸: {self.width}mm × {self.height}mm")
#         print(f"方向: {self.orientation}")
#         print(f"纸张: {self.paper_type}")
#         print(f"分辨率: {self.resolution}")
#         print(f"颜色: {self.color_mode}")
#         print(f"边距: 上{self.margin_top}mm, 下{self.margin_bottom}mm, 左{self.margin_left}mm, 右{self.margin_right}mm")


# class PrintMatcher:
#     """打印参数匹配器"""
#     def __init__(self):
#         self.presets = {
#             "1": PrintSpecification(60, 40, "WPS标准小票"),
#             "2": PrintSpecification(70, 60, "常用收据"),
#             "3": PrintSpecification(80, 60, "标准小票"),
#             "4": PrintSpecification(100, 70, "中等规格"),
#             "5": PrintSpecification(120, 80, "大规格票据"),
#             "6": PrintSpecification(210, 297, "A4纵向"),
#         }
#         self.saved_configs = {}
#         self.load_configs()
    
#     def load_configs(self):
#         """加载配置"""
#         if os.path.exists("configs.json"):
#             try:
#                 with open("configs.json", "r", encoding="utf-8") as f:
#                     data = json.load(f)
#                     for key, config in data.items():
#                         spec = PrintSpecification(config["width"], config["height"], config["name"])
#                         for attr in ["margin_top", "margin_bottom", "margin_left", "margin_right", 
#                                     "orientation", "paper_type", "resolution", "color_mode", "duplex"]:
#                             if attr in config:
#                                 setattr(spec, attr, config[attr])
#                         self.saved_configs[key] = spec
#             except Exception as e:
#                 print(f"加载配置出错: {e}")
    
#     def save_configs(self):
#         """保存配置"""
#         data = {}
#         for key, spec in self.saved_configs.items():
#             data[key] = {
#                 "name": spec.name,
#                 "width": spec.width,
#                 "height": spec.height,
#                 "margin_top": spec.margin_top,
#                 "margin_bottom": spec.margin_bottom,
#                 "margin_left": spec.margin_left,
#                 "margin_right": spec.margin_right,
#                 "orientation": spec.orientation,
#                 "paper_type": spec.paper_type,
#                 "resolution": spec.resolution,
#                 "color_mode": spec.color_mode,
#                 "duplex": spec.duplex,
#             }
        
#         try:
#             with open("configs.json", "w", encoding="utf-8") as f:
#                 json.dump(data, f, ensure_ascii=False, indent=2)
#         except Exception as e:
#             print(f"保存配置出错: {e}")
    
#     def clear_screen(self):
#         """清屏"""
#         os.system('cls' if os.name == 'nt' else 'clear')
    
#     def show_menu(self):
#         """显示主菜单"""
#         self.clear_screen()
#         print("=" * 60)
#         print("        打印参数快速匹配程序")
#         print("=" * 60)
#         print("\n预设规格:")
#         for key, spec in self.presets.items():
#             print(f"  {key}. {spec.name} ({spec.width}×{spec.height}mm)")
#         print("\n其他选项:")
#         print("  7. 自定义尺寸")
#         print("  8. 加载已保存配置")
#         print("  9. 查看当前配置")
#         print("  0. 退出程序")
#         print("=" * 60)
    
#     def adjust_params(self, spec):
#         """调整参数"""
#         while True:
#             spec.display()
#             print("\n调整选项:")
#             print("1. 调整边距   2. 调整方向   3. 调整纸张类型")
#             print("4. 调整分辨率 5. 调整颜色   6. 保存配置")
#             print("0. 返回主菜单")
            
#             choice = input("\n请选择操作: ")
            
#             if choice == "1":
#                 self.adjust_margins(spec)
#             elif choice == "2":
#                 self.adjust_orientation(spec)
#             elif choice == "3":
#                 self.adjust_paper_type(spec)
#             elif choice == "4":
#                 self.adjust_resolution(spec)
#             elif choice == "5":
#                 self.adjust_color_mode(spec)
#             elif choice == "6":
#                 self.save_spec(spec)
#             elif choice == "0":
#                 return spec
#             else:
#                 print("无效选择！")
    
#     def adjust_margins(self, spec):
#         """调整边距"""
#         try:
#             print(f"\n当前边距: 上{spec.margin_top} 下{spec.margin_bottom} 左{spec.margin_left} 右{spec.margin_right}")
#             top = input("上边距(mm)[回车保持当前]: ")
#             if top: spec.margin_top = int(top)
            
#             bottom = input("下边距(mm)[回车保持当前]: ")
#             if bottom: spec.margin_bottom = int(bottom)
            
#             left = input("左边距(mm)[回车保持当前]: ")
#             if left: spec.margin_left = int(left)
            
#             right = input("右边距(mm)[回车保持当前]: ")
#             if right: spec.margin_right = int(right)
#         except ValueError:
#             print("请输入数字！")
    
#     def adjust_orientation(self, spec):
#         """调整方向"""
#         print(f"\n当前方向: {spec.orientation}")
#         print("1. 纵向")
#         print("2. 横向")
#         choice = input("请选择: ")
#         spec.orientation = "纵向" if choice == "1" else "横向"
    
#     def adjust_paper_type(self, spec):
#         """调整纸张类型"""
#         papers = ["普通纸", "照片纸", "信封", "标签纸", "卡片纸"]
#         print(f"\n当前纸张: {spec.paper_type}")
#         for i, paper in enumerate(papers, 1):
#             print(f"{i}. {paper}")
#         try:
#             choice = int(input("请选择: "))
#             if 1 <= choice <= len(papers):
#                 spec.paper_type = papers[choice-1]
#         except ValueError:
#             print("无效选择！")
    
#     def adjust_resolution(self, spec):
#         """调整分辨率"""
#         resolutions = ["300dpi", "600dpi", "1200dpi"]
#         print(f"\n当前分辨率: {spec.resolution}")
#         for i, res in enumerate(resolutions, 1):
#             print(f"{i}. {res}")
#         try:
#             choice = int(input("请选择: "))
#             if 1 <= choice <= len(resolutions):
#                 spec.resolution = resolutions[choice-1]
#         except ValueError:
#             print("无效选择！")
    
#     def adjust_color_mode(self, spec):
#         """调整颜色模式"""
#         modes = ["彩色", "灰度", "黑白"]
#         print(f"\n当前颜色模式: {spec.color_mode}")
#         for i, mode in enumerate(modes, 1):
#             print(f"{i}. {mode}")
#         try:
#             choice = int(input("请选择: "))
#             if 1 <= choice <= len(modes):
#                 spec.color_mode = modes[choice-1]
#         except ValueError:
#             print("无效选择！")
    
#     def save_spec(self, spec):
#         """保存配置"""
#         key = input("请输入保存名称(英文字母): ")
#         if key:
#             self.saved_configs[key] = spec
#             self.save_configs()
#             print(f"配置 '{spec.name}' 已保存为 '{key}'")
    
#     def run(self):
#         """运行主程序"""
#         while True:
#             self.show_menu()
#             choice = input("\n请选择: ")
            
#             if choice == "0":
#                 print("感谢使用，再见！")
#                 break
            
#             elif choice in self.presets:
#                 spec = self.presets[choice]
#                 adjusted = self.adjust_params(spec)
#                 if adjusted:
#                     self.show_result(adjusted)
            
#             elif choice == "7":
#                 self.custom_spec()
            
#             elif choice == "8":
#                 self.load_saved()
            
#             elif choice == "9":
#                 self.show_all_configs()
            
#             else:
#                 print("无效选择！")
            
#             input("\n按回车键继续...")
    
#     def custom_spec(self):
#         """自定义规格"""
#         print("\n自定义打印规格")
#         try:
#             name = input("规格名称: ")
#             width = int(input("宽度(mm): "))
#             height = int(input("高度(mm): "))
#             spec = PrintSpecification(width, height, name)
#             adjusted = self.adjust_params(spec)
#             if adjusted:
#                 self.show_result(adjusted)
#         except ValueError:
#             print("输入无效！")
    
#     def load_saved(self):
#         """加载保存的配置"""
#         if not self.saved_configs:
#             print("暂无保存的配置！")
#             return
        
#         print("\n已保存的配置:")
#         for key, spec in self.saved_configs.items():
#             print(f"  {key}: {spec.name} ({spec.width}×{spec.height}mm)")
        
#         key = input("\n输入配置名称加载: ")
#         if key in self.saved_configs:
#             spec = self.saved_configs[key]
#             adjusted = self.adjust_params(spec)
#             if adjusted:
#                 self.show_result(adjusted)
#         else:
#             print("配置不存在！")
    
#     def show_all_configs(self):
#         """显示所有配置"""
#         print("\n所有预设配置:")
#         for key, spec in self.presets.items():
#             spec.display()
        
#         if self.saved_configs:
#             print("\n已保存的配置:")
#             for key, spec in self.saved_configs.items():
#                 spec.display()
    
#     def show_result(self, spec):
#         """显示结果"""
#         self.clear_screen()
#         print("=" * 60)
#         print("配置完成！")
#         print("=" * 60)
#         spec.display()
        
#         # 生成配置文件
#         config = {
#             "name": spec.name,
#             "width": spec.width,
#             "height": spec.height,
#             "orientation": spec.orientation,
#             "paper_type": spec.paper_type,
#             "resolution": spec.resolution,
#             "color_mode": spec.color_mode,
#             "duplex": spec.duplex,
#             "margins": {
#                 "top": spec.margin_top,
#                 "bottom": spec.margin_bottom,
#                 "left": spec.margin_left,
#                 "right": spec.margin_right,
#             },
#             "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
#         }
        
#         filename = f"{spec.name.replace(' ', '_')}_config.json"
#         with open(filename, "w", encoding="utf-8") as f:
#             json.dump(config, f, ensure_ascii=False, indent=2)
        
#         print(f"\n配置已保存到: {filename}")
#         print("=" * 60)


# def main():
#     """主函数"""
#     try:
#         # 检查Python版本
#         if sys.version_info < (3, 6):
#             print("需要Python 3.6或更高版本！")
#             return
        
#         # 创建必要文件夹
#         if not os.path.exists("exports"):
#             os.makedirs("exports")
        
#         # 运行程序
#         matcher = PrintMatcher()
#         matcher.run()
        
#     except KeyboardInterrupt:
#         print("\n\n程序已中断")
#     except Exception as e:
#         print(f"\n程序错误: {e}")
#         import traceback
#         traceback.print_exc()


# if __name__ == "__main__":
#     main()



# import sys
# import json
# import os
# from datetime import datetime

# class PrintSpecification:
#     def __init__(self, width, height, name=None):
#         self.width = width
#         self.height = height
#         self.name = name if name else f"{width}×{height}"
#         self.margin_top = 10  # 默认上边距 (mm)
#         self.margin_bottom = 10  # 默认下边距 (mm)
#         self.margin_left = 10  # 默认左边距 (mm)
#         self.margin_right = 10  # 默认右边距 (mm)
#         self.orientation = "纵向"  # 默认方向
#         self.paper_type = "普通纸"  # 纸张类型
#         self.resolution = "300dpi"  # 打印分辨率
#         self.color_mode = "彩色"  # 颜色模式
#         self.duplex = "单面"  # 单双面

#     def update_margins(self, top, bottom, left, right):
#         """更新边距设置"""
#         self.margin_top = top
#         self.margin_bottom = bottom
#         self.margin_left = left
#         self.margin_right = right

#     def update_orientation(self, orientation):
#         """更新打印方向"""
#         if orientation in ["纵向", "横向"]:
#             self.orientation = orientation
#             return True
#         return False

#     def update_paper_type(self, paper_type):
#         """更新纸张类型"""
#         self.paper_type = paper_type

#     def display(self):
#         """显示规格详情"""
#         print(f"\n{'='*60}")
#         print(f"规格名称: {self.name}")
#         print(f"尺寸: {self.width}mm × {self.height}mm")
#         print(f"方向: {self.orientation}")
#         print(f"纸张类型: {self.paper_type}")
#         print(f"分辨率: {self.resolution}")
#         print(f"颜色模式: {self.color_mode}")
#         print(f"单双面: {self.duplex}")
#         print(f"边距: 上{self.margin_top}mm, 下{self.margin_bottom}mm, "
#               f"左{self.margin_left}mm, 右{self.margin_right}mm")
#         print(f"{'='*60}")

#     def to_dict(self):
#         """转换为字典格式"""
#         return {
#             "name": self.name,
#             "width": self.width,
#             "height": self.height,
#             "orientation": self.orientation,
#             "paper_type": self.paper_type,
#             "resolution": self.resolution,
#             "color_mode": self.color_mode,
#             "duplex": self.duplex,
#             "margin_top": self.margin_top,
#             "margin_bottom": self.margin_bottom,
#             "margin_left": self.margin_left,
#             "margin_right": self.margin_right
#         }


# class PrintParameterMatcher:
#     def __init__(self):
#         # 预设常用打印规格
#         self.presets = {
#             "1": PrintSpecification(60, 40, "WPS标准小票"),
#             "2": PrintSpecification(70, 60, "常用收据"),
#             "3": PrintSpecification(80, 60, "标准小票"),
#             "4": PrintSpecification(100, 70, "中等规格"),
#             "5": PrintSpecification(120, 80, "大规格票据"),
#             "6": PrintSpecification(210, 297, "A4纵向"),
#             "7": PrintSpecification(297, 210, "A4横向"),
#             "8": PrintSpecification(148, 210, "A5纵向"),
#             "9": PrintSpecification(105, 148, "A6卡片")
#         }
        
#         # 纸张类型选项
#         self.paper_types = [
#             "普通纸", "照片纸", "信封", "标签纸", 
#             "卡片纸", "透明胶片", "再生纸"
#         ]
        
#         # 分辨率选项
#         self.resolutions = ["300dpi", "600dpi", "1200dpi", "2400dpi"]
        
#         # 颜色模式选项
#         self.color_modes = ["彩色", "灰度", "黑白"]
        
#         # 用户保存的配置
#         self.saved_configs = {}
#         self.load_configs()
        
#     def load_configs(self):
#         """加载已保存的配置"""
#         config_file = "print_configs.json"
#         if os.path.exists(config_file):
#             try:
#                 with open(config_file, 'r', encoding='utf-8') as f:
#                     data = json.load(f)
#                     for key, config in data.items():
#                         spec = PrintSpecification(
#                             config["width"], 
#                             config["height"], 
#                             config["name"]
#                         )
#                         spec.margin_top = config["margin_top"]
#                         spec.margin_bottom = config["margin_bottom"]
#                         spec.margin_left = config["margin_left"]
#                         spec.margin_right = config["margin_right"]
#                         spec.orientation = config["orientation"]
#                         spec.paper_type = config["paper_type"]
#                         spec.resolution = config["resolution"]
#                         spec.color_mode = config["color_mode"]
#                         spec.duplex = config["duplex"]
#                         self.saved_configs[key] = spec
#             except Exception as e:
#                 print(f"加载配置时出错: {e}")
    
#     def save_configs(self):
#         """保存配置到文件"""
#         config_file = "print_configs.json"
#         data = {}
#         for key, spec in self.saved_configs.items():
#             data[key] = spec.to_dict()
        
#         try:
#             with open(config_file, 'w', encoding='utf-8') as f:
#                 json.dump(data, f, ensure_ascii=False, indent=2)
#             print(f"\n配置已保存到 {config_file}")
#         except Exception as e:
#             print(f"保存配置时出错: {e}")
    
#     def clear_screen(self):
#         """清屏函数"""
#         os.system('cls' if os.name == 'nt' else 'clear')
    
#     def display_presets(self):
#         """显示预设规格列表"""
#         print("\n预设打印规格:")
#         print("-" * 40)
#         for key, spec in self.presets.items():
#             print(f"{key}. {spec.name} ({spec.width}mm × {spec.height}mm)")
#         print("-" * 40)
#         print("10. 自定义尺寸")
#         print("11. 查看/加载已保存的配置")
#         print("0. 退出程序")
#         print("-" * 40)
    
#     def display_saved_configs(self):
#         """显示已保存的配置"""
#         if not self.saved_configs:
#             print("\n暂无已保存的配置。")
#             return None
        
#         print("\n已保存的配置:")
#         print("-" * 40)
#         for key, spec in self.saved_configs.items():
#             print(f"{key}. {spec.name} ({spec.width}mm × {spec.height}mm)")
#         print("-" * 40)
        
#         choice = input("选择要加载的配置编号(输入0返回): ")
#         return choice
    
#     def create_custom_spec(self):
#         """创建自定义规格"""
#         print("\n创建自定义打印规格")
#         print("-" * 40)
        
#         try:
#             name = input("请输入规格名称(例如: 我的票据): ").strip()
#             width = int(input("请输入宽度(mm): "))
#             height = int(input("请输入高度(mm): "))
            
#             if width <= 0 or height <= 0:
#                 print("错误: 尺寸必须为正数!")
#                 return None
                
#             spec = PrintSpecification(width, height, name)
#             print(f"\n已创建自定义规格: {name} ({width}mm × {height}mm)")
#             return spec
            
#         except ValueError:
#             print("错误: 请输入有效的数字!")
#             return None
    
#     def adjust_parameters(self, spec):
#         """调整打印参数"""
#         while True:
#             spec.display()
            
#             print("\n调整选项:")
#             print("1. 调整边距")
#             print("2. 调整打印方向")
#             print("3. 调整纸张类型")
#             print("4. 调整分辨率")
#             print("5. 调整颜色模式")
#             print("6. 调整单双面打印")
#             print("7. 保存此配置")
#             print("8. 完成调整")
#             print("0. 取消并返回主菜单")
            
#             choice = input("\n请选择操作: ")
            
#             if choice == "1":
#                 self.adjust_margins(spec)
#             elif choice == "2":
#                 self.adjust_orientation(spec)
#             elif choice == "3":
#                 self.adjust_paper_type(spec)
#             elif choice == "4":
#                 self.adjust_resolution(spec)
#             elif choice == "5":
#                 self.adjust_color_mode(spec)
#             elif choice == "6":
#                 self.adjust_duplex(spec)
#             elif choice == "7":
#                 self.save_current_config(spec)
#             elif choice == "8":
#                 return spec
#             elif choice == "0":
#                 return None
#             else:
#                 print("无效选择，请重试。")
    
#     def adjust_margins(self, spec):
#         """调整边距"""
#         print("\n调整边距 (单位: mm)")
#         print("当前值:")
#         print(f"  上边距: {spec.margin_top}mm")
#         print(f"  下边距: {spec.margin_bottom}mm")
#         print(f"  左边距: {spec.margin_left}mm")
#         print(f"  右边距: {spec.margin_right}mm")
        
#         try:
#             top = input(f"请输入上边距 (当前: {spec.margin_top}mm, 直接回车保持当前): ")
#             bottom = input(f"请输入下边距 (当前: {spec.margin_bottom}mm, 直接回车保持当前): ")
#             left = input(f"请输入左边距 (当前: {spec.margin_left}mm, 直接回车保持当前): ")
#             right = input(f"请输入右边距 (当前: {spec.margin_right}mm, 直接回车保持当前): ")
            
#             if top:
#                 spec.margin_top = int(top)
#             if bottom:
#                 spec.margin_bottom = int(bottom)
#             if left:
#                 spec.margin_left = int(left)
#             if right:
#                 spec.margin_right = int(right)
                
#             print("边距已更新!")
            
#         except ValueError:
#             print("错误: 请输入有效的数字!")
    
#     def adjust_orientation(self, spec):
#         """调整打印方向"""
#         print(f"\n当前方向: {spec.orientation}")
#         print("1. 纵向")
#         print("2. 横向")
        
#         choice = input("请选择方向: ")
#         if choice == "1":
#             spec.update_orientation("纵向")
#             print("已设置为纵向")
#         elif choice == "2":
#             spec.update_orientation("横向")
#             print("已设置为横向")
#         else:
#             print("保持当前方向不变")
    
#     def adjust_paper_type(self, spec):
#         """调整纸张类型"""
#         print(f"\n当前纸张类型: {spec.paper_type}")
#         print("可选的纸张类型:")
#         for i, paper_type in enumerate(self.paper_types, 1):
#             print(f"{i}. {paper_type}")
        
#         try:
#             choice = int(input("请选择纸张类型: "))
#             if 1 <= choice <= len(self.paper_types):
#                 spec.update_paper_type(self.paper_types[choice-1])
#                 print(f"纸张类型已更新为: {self.paper_types[choice-1]}")
#             else:
#                 print("无效选择，保持当前类型不变。")
#         except ValueError:
#             print("无效输入，保持当前类型不变。")
    
#     def adjust_resolution(self, spec):
#         """调整分辨率"""
#         print(f"\n当前分辨率: {spec.resolution}")
#         print("可选的分辨率:")
#         for i, resolution in enumerate(self.resolutions, 1):
#             print(f"{i}. {resolution}")
        
#         try:
#             choice = int(input("请选择分辨率: "))
#             if 1 <= choice <= len(self.resolutions):
#                 spec.resolution = self.resolutions[choice-1]
#                 print(f"分辨率已更新为: {self.resolutions[choice-1]}")
#             else:
#                 print("无效选择，保持当前分辨率不变。")
#         except ValueError:
#             print("无效输入，保持当前分辨率不变。")
    
#     def adjust_color_mode(self, spec):
#         """调整颜色模式"""
#         print(f"\n当前颜色模式: {spec.color_mode}")
#         print("可选的颜色模式:")
#         for i, color_mode in enumerate(self.color_modes, 1):
#             print(f"{i}. {color_mode}")
        
#         try:
#             choice = int(input("请选择颜色模式: "))
#             if 1 <= choice <= len(self.color_modes):
#                 spec.color_mode = self.color_modes[choice-1]
#                 print(f"颜色模式已更新为: {self.color_modes[choice-1]}")
#             else:
#                 print("无效选择，保持当前模式不变。")
#         except ValueError:
#             print("无效输入，保持当前模式不变。")
    
#     def adjust_duplex(self, spec):
#         """调整单双面打印"""
#         print(f"\n当前单双面设置: {spec.duplex}")
#         print("1. 单面打印")
#         print("2. 双面打印")
        
#         choice = input("请选择单双面设置: ")
#         if choice == "1":
#             spec.duplex = "单面"
#             print("已设置为单面打印")
#         elif choice == "2":
#             spec.duplex = "双面"
#             print("已设置为双面打印")
#         else:
#             print("保持当前设置不变")
    
#     def save_current_config(self, spec):
#         """保存当前配置"""
#         print(f"\n保存配置: {spec.name}")
#         key = input("请输入保存的配置编号/名称 (例如: my_receipt): ").strip()
        
#         if key:
#             self.saved_configs[key] = spec
#             self.save_configs()
#         else:
#             print("配置编号不能为空!")
    
#     def print_summary(self, spec):
#         """打印最终配置摘要"""
#         self.clear_screen()
#         print("\n" + "="*60)
#         print("打印参数配置完成!")
#         print("="*60)
#         spec.display()
        
#         # 生成配置代码
#         print("\n配置代码 (可用于编程):")
#         print("-"*40)
#         config_code = f"""
# # 打印配置: {spec.name}
# print_config = {{
#     "name": "{spec.name}",
#     "width": {spec.width},
#     "height": {spec.height},
#     "orientation": "{spec.orientation}",
#     "paper_type": "{spec.paper_type}",
#     "resolution": "{spec.resolution}",
#     "color_mode": "{spec.color_mode}",
#     "duplex": "{spec.duplex}",
#     "margins": {{
#         "top": {spec.margin_top},
#         "bottom": {spec.margin_bottom},
#         "left": {spec.margin_left},
#         "right": {spec.margin_right}
#     }}
# }}
# """
#         print(config_code)
#         print("-"*40)
        
#         # 保存到文件选项
#         save_to_file = input("\n是否将配置保存到文件? (y/n): ").lower()
#         if save_to_file == 'y':
#             filename = f"print_config_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
#             try:
#                 with open(filename, 'w', encoding='utf-8') as f:
#                     f.write(f"打印配置: {spec.name}\n")
#                     f.write(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
#                     f.write("="*60 + "\n")
#                     f.write(f"尺寸: {spec.width}mm × {spec.height}mm\n")
#                     f.write(f"方向: {spec.orientation}\n")
#                     f.write(f"纸张类型: {spec.paper_type}\n")
#                     f.write(f"分辨率: {spec.resolution}\n")
#                     f.write(f"颜色模式: {spec.color_mode}\n")
#                     f.write(f"单双面: {spec.duplex}\n")
#                     f.write(f"边距: 上{spec.margin_top}mm, 下{spec.margin_bottom}mm, "
#                            f"左{spec.margin_left}mm, 右{spec.margin_right}mm\n")
#                 print(f"配置已保存到文件: {filename}")
#             except Exception as e:
#                 print(f"保存文件时出错: {e}")
    
#     def run(self):
#         """运行主程序"""
#         self.clear_screen()
#         print("="*60)
#         print("交互式打印参数快速匹配程序")
#         print("="*60)
        
#         while True:
#             print("\n主菜单")
#             self.display_presets()
            
#             choice = input("\n请选择规格编号: ")
            
#             if choice == "0":
#                 print("\n感谢使用，再见!")
#                 break
            
#             elif choice == "10":
#                 spec = self.create_custom_spec()
#                 if spec:
#                     adjusted_spec = self.adjust_parameters(spec)
#                     if adjusted_spec:
#                         self.print_summary(adjusted_spec)
            
#             elif choice == "11":
#                 saved_choice = self.display_saved_configs()
#                 if saved_choice and saved_choice != "0":
#                     if saved_choice in self.saved_configs:
#                         spec = self.saved_configs[saved_choice]
#                         print(f"\n已加载配置: {spec.name}")
#                         adjusted_spec = self.adjust_parameters(spec)
#                         if adjusted_spec:
#                             self.print_summary(adjusted_spec)
#                     else:
#                         print("无效的配置编号!")
            
#             elif choice in self.presets:
#                 spec = self.presets[choice]
#                 print(f"\n已选择: {spec.name}")
#                 adjusted_spec = self.adjust_parameters(spec)
#                 if adjusted_spec:
#                     self.print_summary(adjusted_spec)
            
#             else:
#                 print("无效选择，请重试。")
            
#             # 询问是否继续
#             continue_choice = input("\n是否继续配置其他规格? (y/n): ").lower()
#             if continue_choice != 'y':
#                 print("\n感谢使用，再见!")
#                 break
            
#             self.clear_screen()


# def main():
#     """主函数"""
#     try:
#         matcher = PrintParameterMatcher()
#         matcher.run()
#     except KeyboardInterrupt:
#         print("\n\n程序被用户中断。")
#         sys.exit(0)
#     except Exception as e:
#         print(f"\n程序运行出错: {e}")
#         sys.exit(1)


# if __name__ == "__main__":
#     main()