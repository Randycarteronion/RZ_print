import os
import sys
import subprocess
import traceback

def main():
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        os.chdir(current_dir)
        
        main_path = os.path.join(current_dir, "main.py")
        
        if not os.path.exists(main_path):
            print(f"错误: 找不到 {main_path}")
            input("按回车键退出...")
            return

        print(f"正在启动: {main_path}")
        print("-" * 40)
        
        # 移除 shell=True，直接使用列表调用，并捕获错误
        # 这样 main.py 的报错会直接显示在当前窗口
        result = subprocess.run(
            [sys.executable, "main.py"],
            cwd=current_dir
        )
        
        print("-" * 40)
        if result.returncode != 0:
            print(f"程序运行异常，返回码: {result.returncode}")
            print("提示：请直接运行 'python main.py' 查看具体语法错误。")
        
    except Exception as e:
        print(f"启动器发生故障: {e}")
        traceback.print_exc()
    
    input("\n[程序运行结束] 按回车键退出...")

if __name__ == "__main__":
    main()