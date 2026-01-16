#!/usr/bin/env python3
"""
修复版自动设置脚本 - 更稳定，兼容性更好
"""

import sys
import os
import json
import platform

def check_python_version():
    """检查Python版本"""
    print("检查Python版本...")
    if sys.version_info < (3, 6):
        print(f"✗ Python版本过低: {sys.version_info.major}.{sys.version_info.minor}")
        print("  需要Python 3.6或更高版本")
        return False
    print(f"✓ Python版本: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    return True

def create_directory_structure():
    """创建目录结构"""
    print("\n创建项目目录...")
    
    directories = ['exports', 'logs', 'backups']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"  创建目录: {directory}")
        else:
            print(f"  目录已存在: {directory}")
    
    return True

def create_config_file():
    """创建配置文件"""
    print("\n创建配置文件...")
    
    config_data = {
        "project_name": "打印参数匹配程序",
        "version": "1.0.0",
        "created_by": "auto_setup_fixed.py",
        "system": platform.system(),
        "python_version": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    }
    
    try:
        with open('project_config.json', 'w', encoding='utf-8') as f:
            json.dump(config_data, f, ensure_ascii=False, indent=2)
        print("✓ 创建 project_config.json")
        return True
    except Exception as e:
        print(f"✗ 创建配置文件失败: {e}")
        return False

def create_simple_runner():
    """创建简单的运行脚本"""
    print("\n创建运行脚本...")
    
    # Windows批处理
    win_runner = '''@echo off
chcp 65001 >nul
title 打印参数程序

echo ========================================
echo     打印参数快速匹配程序
echo ========================================

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python!
    pause
    exit /b 1
)

echo 正在启动程序...
echo.

python main.py

echo.
pause
'''
    
    # Python安全运行器
    py_runner = '''#!/usr/bin/env python3
"""
安全运行器 - 捕获所有异常
"""

import sys
import traceback

def main():
    try:
        # 导入主程序
        from main import main as app_main
        app_main()
    except KeyboardInterrupt:
        print("\\n程序被用户中断")
    except Exception as e:
        print("=" * 50)
        print("程序运行出错!")
        print("=" * 50)
        print(f"错误: {type(e).__name__}")
        print(f"详情: {str(e)}")
        print("\\n堆栈跟踪:")
        traceback.print_exc()
        print("=" * 50)
        input("\\n按回车键退出...")

if __name__ == "__main__":
    main()
'''
    
    try:
        # 创建批处理文件
        with open('run_fixed.cmd', 'w', encoding='utf-8') as f:
            f.write(win_runner)
        print("✓ 创建 run_fixed.cmd")
        
        # 创建Python运行器
        with open('run_safe.py', 'w', encoding='utf-8') as f:
            f.write(py_runner)
        print("✓ 创建 run_safe.py")
        
        return True
    except Exception as e:
        print(f"✗ 创建运行脚本失败: {e}")
        return False

def create_readme():
    """创建README文件"""
    print("\n创建说明文档...")
    
    readme_content = """# 打印参数快速匹配程序

## 简介
交互式打印参数匹配程序，支持WPS和其他常见打印规格。

## 快速开始

### Windows用户
1. 双击 `run_fixed.cmd`
2. 或运行 `python main.py`

### 功能特点
- 支持预设打印规格（60×40、70×60等）
- 自定义尺寸设置
- 参数调整（边距、方向、纸张类型等）
- 配置保存和加载

## 预设规格
- WPS标准小票 (60×40mm)
- 常用收据 (70×60mm)
- 标准小票 (80×60mm)
- 中等规格 (100×70mm)
- 大规格票据 (120×80mm)
- A4纵向 (210×297mm)

## 使用说明
运行程序后，按照菜单提示操作即可。

## 系统要求
- Python 3.6或更高版本
- 不需要额外依赖库

## 故障排除
如果程序闪退：
1. 确保安装了Python 3.6+
2. 以管理员身份运行
3. 检查文件是否在同一个文件夹

## 联系方式
如有问题，请查看错误信息或重新运行程序。
"""
    
    try:
        with open('README_FIXED.md', 'w', encoding='utf-8') as f:
            f.write(readme_content)
        print("✓ 创建 README_FIXED.md")
        return True
    except Exception as e:
        print(f"✗ 创建README失败: {e}")
        return False

def setup_venv():
    """设置虚拟环境（可选）"""
    print("\n设置虚拟环境（可选）...")
    
    choice = input("是否创建Python虚拟环境? (y/n): ").lower()
    if choice != 'y':
        print("  跳过虚拟环境创建")
        return True
    
    try:
        import venv
        import subprocess
        
        venv_dir = 'venv'
        
        # 检查是否已存在
        if os.path.exists(venv_dir):
            print(f"  虚拟环境已存在: {venv_dir}")
            return True
        
        # 创建虚拟环境
        print(f"  创建虚拟环境: {venv_dir}")
        venv.create(venv_dir, with_pip=True)
        
        # 根据系统设置激活脚本
        if platform.system() == 'Windows':
            activate_cmd = f'''@echo off
echo 激活虚拟环境...
call {venv_dir}\\Scripts\\activate.bat
python main.py
pause
'''
            with open('activate_venv.cmd', 'w') as f:
                f.write(activate_cmd)
            print("✓ 创建 activate_venv.cmd")
        
        print("✓ 虚拟环境创建成功")
        return True
        
    except Exception as e:
        print(f"✗ 创建虚拟环境失败: {e}")
        print("  继续使用系统Python")
        return True  # 不视为致命错误

def main():
    """主函数"""
    try:
        print("=" * 60)
        print("     打印参数程序 - 自动设置")
        print("=" * 60)
        
        # 显示系统信息
        print(f"操作系统: {platform.system()} {platform.release()}")
        print(f"Python路径: {sys.executable}")
        print()
        
        # 检查Python版本
        if not check_python_version():
            input("\n按回车键退出...")
            return
        
        # 执行设置步骤
        steps = [
            ("创建目录结构", create_directory_structure),
            ("创建配置文件", create_config_file),
            ("创建运行脚本", create_simple_runner),
            ("创建说明文档", create_readme),
            ("设置虚拟环境", setup_venv),
        ]
        
        success = True
        for step_name, step_func in steps:
            print(f"\n[{step_name}]")
            try:
                if not step_func():
                    print(f"✗ {step_name} 失败")
                    success = False
            except Exception as e:
                print(f"✗ {step_name} 出错: {e}")
                success = False
        
        # 结果总结
        print("\n" + "=" * 60)
        if success:
            print("✓ 设置完成!")
            print("\n下一步:")
            print("1. 双击 run_fixed.cmd 运行程序")
            print("2. 或运行 python main.py")
            print("3. 或运行 python run_safe.py")
        else:
            print("⚠ 设置部分完成，某些步骤失败")
            print("\n建议:")
            print("1. 检查文件权限")
            print("2. 以管理员身份运行此脚本")
            print("3. 手动创建缺失的文件")
        
        print("\n按回车键退出..." + " " * 30)  # 添加空格确保提示可见
        input()
        
    except KeyboardInterrupt:
        print("\n\n设置被用户中断")
    except Exception as e:
        print(f"\n设置过程中发生未知错误: {e}")
        import traceback
        traceback.print_exc()
        input("\n按回车键退出...")

if __name__ == "__main__":
    main()
# #!/usr/bin/env python3
# """
# 自动化环境配置脚本
# 用于检查和设置运行环境
# """

# import os
# import sys
# import subprocess
# import platform
# import json
# from pathlib import Path


# class EnvironmentSetup:
#     """环境设置类"""
    
#     def __init__(self):
#         self.system = platform.system()
#         self.required_python = (3, 6)
#         self.project_name = "PrintParamMatcher"
        
#     def check_python_version(self):
#         """检查Python版本"""
#         print("检查Python版本...")
#         if sys.version_info < self.required_python:
#             print(f"✗ 需要Python {self.required_python[0]}.{self.required_python[1]}或更高版本")
#             print(f"  当前版本: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
#             return False
#         print(f"✓ Python版本: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
#         return True
    
#     def check_required_files(self):
#         """检查必要文件"""
#         print("\n检查必要文件...")
#         required_files = ["main.py", "run.cmd", "run.sh"]
#         missing_files = []
        
#         for file in required_files:
#             if os.path.exists(file):
#                 print(f"✓ {file}")
#             else:
#                 print(f"✗ {file} (缺失)")
#                 missing_files.append(file)
        
#         return missing_files
    
#     def create_venv(self):
#         """创建虚拟环境"""
#         print("\n设置虚拟环境...")
        
#         venv_path = "venv"
#         if os.path.exists(venv_path):
#             print(f"✓ 虚拟环境已存在: {venv_path}")
#             return True
        
#         try:
#             # 创建虚拟环境
#             import venv
#             builder = venv.EnvBuilder(with_pip=True)
#             builder.create(venv_path)
#             print(f"✓ 已创建虚拟环境: {venv_path}")
            
#             # 生成激活脚本
#             self.create_activation_scripts()
#             return True
            
#         except Exception as e:
#             print(f"✗ 创建虚拟环境失败: {e}")
#             print("  尝试使用系统Python继续运行...")
#             return False
    
#     def create_activation_scripts(self):
#         """创建激活脚本"""
#         # Windows激活脚本
#         with open("activate_venv.cmd", "w") as f:
#             f.write("@echo off\n")
#             f.write("echo 激活虚拟环境...\n")
#             f.write("call venv\\Scripts\\activate.bat\n")
#             f.write("echo 虚拟环境已激活\n")
#             f.write("echo 运行程序请使用: python main.py\n")
#             f.write("pause\n")
        
#         # Linux/macOS激活脚本
#         with open("activate_venv.sh", "w") as f:
#             f.write("#!/bin/bash\n")
#             f.write("echo '激活虚拟环境...'\n")
#             f.write("source venv/bin/activate\n")
#             f.write("echo '虚拟环境已激活'\n")
#             f.write("echo '运行程序请使用: python main.py'\n")
        
#         # 设置执行权限
#         if self.system != "Windows":
#             os.chmod("activate_venv.sh", 0o755)
    
#     def create_project_structure(self):
#         """创建项目结构"""
#         print("\n创建项目结构...")
        
#         directories = ["exports", "logs", "templates", "docs"]
#         for directory in directories:
#             if not os.path.exists(directory):
#                 os.makedirs(directory)
#                 print(f"✓ 创建目录: {directory}")
        
#         # 创建配置文件
#         config = {
#             "project": self.project_name,
#             "version": "1.0.0",
#             "author": "打印参数匹配程序",
#             "last_setup": platform.node(),
#             "setup_date": platform.python_version(),
#         }
        
#         with open("project_info.json", "w", encoding="utf-8") as f:
#             json.dump(config, f, indent=2, ensure_ascii=False)
        
#         print("✓ 创建项目配置文件")
    
#     def create_gitignore(self):
#         """创建.gitignore文件"""
#         gitignore_content = """# Python
# __pycache__/
# *.py[cod]
# *$py.class
# *.so
# .Python
# build/
# develop-eggs/
# dist/
# downloads/
# eggs/
# .eggs/
# lib/
# lib64/
# parts/
# sdist/
# var/
# wheels/
# *.egg-info/
# .installed.cfg
# *.egg

# # Virtual Environment
# venv/
# env/
# ENV/
# env.bak/
# venv.bak/

# # IDE
# .vscode/
# .idea/
# *.swp
# *.swo
# *~

# # OS
# .DS_Store
# .DS_Store?
# ._*
# .Spotlight-V100
# .Trashes
# ehthumbs.db
# Thumbs.db

# # Project
# configs.json
# exports/*
# !exports/.gitkeep
# logs/*
# !logs/.gitkeep

# # Temporary files
# *.tmp
# *.temp
# """
        
#         with open(".gitignore", "w", encoding="utf-8") as f:
#             f.write(gitignore_content)
#         print("✓ 创建.gitignore文件")
    
#     def show_system_info(self):
#         """显示系统信息"""
#         print("\n" + "="*50)
#         print("系统信息:")
#         print(f"  操作系统: {self.system} {platform.release()}")
#         print(f"  处理器: {platform.processor()}")
#         print(f"  机器类型: {platform.machine()}")
#         print(f"  Python路径: {sys.executable}")
#         print("="*50)
    
#     def create_readme(self):
#         """创建README文件"""
#         readme_content = f"""# {self.project_name}

# 交互式打印参数快速匹配程序

# ## 功能特点
# - 支持WPS和其他常见打印规格
# - 交互式参数调整
# - 自定义规格设置
# - 配置保存和加载
# - 跨平台运行

# ## 快速开始

# ### Windows用户
# 1. 双击 `run.cmd` 运行程序
# 2. 或运行 `python main.py`

# ### Linux/macOS用户
# 1. 运行 `chmod +x run.sh`
# 2. 运行 `./run.sh`
# 3. 或运行 `python3 main.py`

# ## 使用说明

# 1. 选择预设规格或自定义尺寸
# 2. 调整打印参数（边距、方向、纸张类型等）
# 3. 保存配置供以后使用
# 4. 导出配置文件

# ## 预设规格
# - WPS标准小票 (60×40mm)
# - 常用收据 (70×60mm)
# - 标准小票 (80×60mm)
# - 中等规格 (100×70mm)
# - 大规格票据 (120×80mm)
# - A4纵向 (210×297mm)

# ## 项目结构
# - `main.py` - 主程序
# - `run.cmd` - Windows启动脚本
# - `run.sh` - Linux/macOS启动脚本
# - `auto_setup.py` - 环境配置脚本
# - `exports/` - 导出文件目录
# - `configs.json` - 保存的配置

# ## 环境要求
# - Python 3.6或更高版本
# - 无需额外依赖库

# ## 许可证
# 本项目仅供学习和个人使用
# """
        
#         with open("README.md", "w", encoding="utf-8") as f:
#             f.write(readme_content)
#         print("✓ 创建README.md文件")
    
#     def run_setup(self):
#         """运行完整设置"""
#         print("="*60)
#         print(f"      {self.project_name} - 环境设置")
#         print("="*60)
        
#         # 显示系统信息
#         self.show_system_info()
        
#         # 检查Python版本
#         if not self.check_python_version():
#             print("\n请安装正确的Python版本后再运行此程序")
#             return False
        
#         # 检查文件
#         missing_files = self.check_required_files()
#         if missing_files:
#             print(f"\n缺少必要文件: {missing_files}")
#             print("请确保所有文件都在同一目录下")
#             return False
        
#         # 创建虚拟环境
#         self.create_venv()
        
#         # 创建项目结构
#         self.create_project_structure()
        
#         # 创建.gitignore
#         self.create_gitignore()
        
#         # 创建README
#         self.create_readme()
        
#         # 完成信息
#         print("\n" + "="*60)
#         print("环境设置完成！")
#         print("\n下一步:")
#         print("1. Windows用户: 双击 run.cmd")
#         print("2. Linux/macOS用户: 运行 ./run.sh")
#         print("3. 或直接运行: python main.py")
#         print("="*60)
        
#         return True


# def main():
#     """主函数"""
#     setup = EnvironmentSetup()
#     try:
#         success = setup.run_setup()
        
#         # 询问是否立即运行程序
#         if success:
#             choice = input("\n是否立即运行程序? (y/n): ").lower()
#             if choice == 'y':
#                 print("\n启动程序...")
#                 os.system('cls' if os.name == 'nt' else 'clear')
#                 os.system('python main.py' if os.name == 'nt' else 'python3 main.py')
    
#     except KeyboardInterrupt:
#         print("\n\n设置被用户中断")
#     except Exception as e:
#         print(f"\n设置过程中出错: {e}")
#         import traceback
#         traceback.print_exc()


# if __name__ == "__main__":
#     main()