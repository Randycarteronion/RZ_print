#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一键创建启动器
"""

import os

# 创建launch.py
launch_content = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys
import subprocess

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(current_dir)
    
    if not os.path.exists("main.py"):
        print("错误: 找不到 main.py 文件")
        input("按回车键退出...")
        return
    
    try:
        subprocess.run([sys.executable, "main.py"])
    except Exception as e:
        print(f"启动失败: {e}")
        input("按回车键退出...")

if __name__ == "__main__":
    main()
'''

# 创建start.bat
bat_content = '''@echo off
cd /d "%~dp0"
python launch.py
pause
'''

# 创建run.py (直接运行main.py)
run_content = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    # 导入并运行main.py
    exec(open("main.py", "r", encoding="utf-8").read())
except Exception as e:
    print(f"运行错误: {e}")
    input("按回车键退出...")
'''

# 写文件
files = {
    "launch.py": launch_content,
    "start.bat": bat_content,
    "run.py": run_content,
    "直接启动.cmd": bat_content  # 中文名的CMD文件
}

for filename, content in files.items():
    try:
        with open(filename, "w", encoding="utf-8" if filename.endswith(".py") else None) as f:
            f.write(content)
        print(f"✓ 创建 {filename}")
    except Exception as e:
        print(f"✗ 创建 {filename} 失败: {e}")

print("\n✓ 启动器创建完成！")
print("\n现在你可以：")
print("1. 双击 launch.py (Python文件)")
print("2. 双击 start.bat (批处理文件)")
print("3. 双击 直接启动.cmd (中文名批处理)")
print("\n如果launch.py双击无效，请先运行一次：")
print("  python launch.py")