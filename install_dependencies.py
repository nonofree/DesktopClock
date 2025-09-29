#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
依赖检查和安装脚本
检查并自动安装所需的Python包
"""

import sys
import subprocess
import importlib

def check_python_version():
    """检查Python版本"""
    if sys.version_info < (3, 7):
        print("错误：需要Python 3.7或更高版本")
        print(f"当前版本：{sys.version}")
        return False
    print(f"✓ Python版本检查通过：{sys.version}")
    return True

def install_package(package_name, version=None):
    """安装Python包"""
    try:
        if version:
            package_spec = f"{package_name}=={version}"
        else:
            package_spec = package_name
            
        print(f"正在安装 {package_spec}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_spec])
        print(f"✓ {package_name} 安装成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {package_name} 安装失败: {e}")
        return False

def check_and_install_package(package_name, import_name=None, version=None):
    """检查包是否已安装，如果没有则安装"""
    if import_name is None:
        import_name = package_name
        
    try:
        importlib.import_module(import_name)
        print(f"✓ {package_name} 已安装")
        return True
    except ImportError:
        print(f"! {package_name} 未安装，正在安装...")
        return install_package(package_name, version)

def check_windows_platform():
    """检查是否为Windows平台"""
    if sys.platform != "win32":
        print("警告：此程序专为Windows平台设计")
        return False
    print("✓ Windows平台检查通过")
    return True

def main():
    """主函数"""
    print("=== 桌面时钟挂件 - 依赖检查与安装 ===\n")
    
    # 检查Python版本
    if not check_python_version():
        sys.exit(1)
    
    # 检查Windows平台
    check_windows_platform()
    
    print("\n--- 检查依赖包 ---")
    
    # 检查和安装依赖包
    packages = [
        ("PyQt5", "PyQt5", "5.15.9"),
        ("pywin32", "win32api", "306"),
    ]
    
    all_success = True
    for package_name, import_name, version in packages:
        if not check_and_install_package(package_name, import_name, version):
            all_success = False
    
    print("\n--- 功能测试 ---")
    
    # 测试PyQt5
    try:
        from PyQt5.QtWidgets import QApplication
        from PyQt5.QtCore import Qt
        print("✓ PyQt5 功能测试通过")
    except ImportError as e:
        print(f"✗ PyQt5 功能测试失败: {e}")
        all_success = False
    
    # 测试Windows API
    try:
        import ctypes
        user32 = ctypes.windll.user32
        print("✓ Windows API 功能测试通过")
    except Exception as e:
        print(f"✗ Windows API 功能测试失败: {e}")
        all_success = False
    
    print("\n" + "="*50)
    if all_success:
        print("✓ 所有依赖检查完成，可以运行桌面时钟程序")
        print("\n运行命令：")
        print("  基础版：python desktop_clock.py")
        print("  高级版：python advanced_desktop_clock.py")
    else:
        print("✗ 存在依赖问题，请检查上述错误信息")
        
    input("\n按回车键退出...")

if __name__ == "__main__":
    main()