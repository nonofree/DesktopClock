#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的环境测试脚本
"""

import sys
import platform

def main():
    print("=== 环境信息 ===")
    print(f"Python版本: {sys.version}")
    print(f"操作系统: {platform.system()} {platform.release()}")
    print(f"架构: {platform.machine()}")
    
    print("\n=== 依赖检查 ===")
    
    # 检查基本模块
    try:
        import tkinter
        print("✓ tkinter 可用")
    except ImportError:
        print("✗ tkinter 不可用")
    
    try:
        import ctypes
        print("✓ ctypes 可用")
    except ImportError:
        print("✗ ctypes 不可用")
        
    print("\n注意：此项目需要在Windows系统上运行PyQt5版本")
    print("在Linux环境下，可以使用tkinter作为替代方案")

if __name__ == "__main__":
    main()