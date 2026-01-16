#!/usr/bin/env python3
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
        print("\n程序被用户中断")
    except Exception as e:
        print("=" * 50)
        print("程序运行出错!")
        print("=" * 50)
        print(f"错误: {type(e).__name__}")
        print(f"详情: {str(e)}")
        print("\n堆栈跟踪:")
        traceback.print_exc()
        print("=" * 50)
        input("\n按回车键退出...")

if __name__ == "__main__":
    main()
