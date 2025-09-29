#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用tkinter的跨平台桌面时钟（兼容版本）
适用于没有PyQt5的环境
"""

import sys
import time
import tkinter as tk
from tkinter import ttk, messagebox, colorchooser
import threading
from datetime import datetime
import json
import os

class DesktopClockTkinter:
    """使用tkinter的桌面时钟"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        self.load_settings()
        self.create_widgets()
        self.start_clock()
        
    def setup_window(self):
        """设置窗口属性"""
        self.root.title("桌面时钟")
        self.root.geometry("320x120")
        
        # 设置窗口属性
        self.root.attributes('-topmost', True)  # 置顶
        self.root.attributes('-alpha', 0.8)     # 透明度
        self.root.overrideredirect(True)        # 无边框
        
        # 设置背景颜色
        self.root.configure(bg='black')
        
        # 绑定右键菜单
        self.root.bind("<Button-3>", self.show_context_menu)
        
        # 绑定拖拽
        self.root.bind("<Button-1>", self.start_drag)
        self.root.bind("<B1-Motion>", self.on_drag)
        
        # 移动到右下角
        self.move_to_corner()
        
    def load_settings(self):
        """加载设置"""
        self.settings_file = "clock_settings.json"
        default_settings = {
            "font_size": 24,
            "font_color": "#FFFFFF",
            "bg_color": "#000000",
            "transparency": 0.8,
            "show_date": True,
            "show_seconds": True,
            "position_x": None,
            "position_y": None
        }
        
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    self.settings = {**default_settings, **json.load(f)}
            else:
                self.settings = default_settings
        except Exception:
            self.settings = default_settings
            
    def save_settings(self):
        """保存设置"""
        try:
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"保存设置失败: {e}")
            
    def create_widgets(self):
        """创建界面组件"""
        # 主框架
        main_frame = tk.Frame(self.root, bg=self.settings["bg_color"])
        main_frame.pack(expand=True, fill='both', padx=5, pady=5)
        
        # 时间标签
        self.time_label = tk.Label(
            main_frame,
            text="00:00:00",
            font=("Arial", self.settings["font_size"], "bold"),
            fg=self.settings["font_color"],
            bg=self.settings["bg_color"]
        )
        self.time_label.pack(expand=True)
        
        # 日期标签
        if self.settings["show_date"]:
            self.date_label = tk.Label(
                main_frame,
                text="2023年1月1日 星期日",
                font=("Arial", self.settings["font_size"] // 2),
                fg=self.settings["font_color"],
                bg=self.settings["bg_color"]
            )
            self.date_label.pack()
        else:
            self.date_label = None
            
        # 绑定右键菜单到所有组件
        main_frame.bind("<Button-3>", self.show_context_menu)
        self.time_label.bind("<Button-3>", self.show_context_menu)
        if self.date_label:
            self.date_label.bind("<Button-3>", self.show_context_menu)
            
        # 绑定拖拽到所有组件
        main_frame.bind("<Button-1>", self.start_drag)
        main_frame.bind("<B1-Motion>", self.on_drag)
        self.time_label.bind("<Button-1>", self.start_drag)
        self.time_label.bind("<B1-Motion>", self.on_drag)
        if self.date_label:
            self.date_label.bind("<Button-1>", self.start_drag)
            self.date_label.bind("<B1-Motion>", self.on_drag)
            
    def start_clock(self):
        """启动时钟更新"""
        self.update_time()
        
    def update_time(self):
        """更新时间显示"""
        now = datetime.now()
        
        # 更新时间
        if self.settings["show_seconds"]:
            time_str = now.strftime("%H:%M:%S")
        else:
            time_str = now.strftime("%H:%M")
        self.time_label.config(text=time_str)
        
        # 更新日期
        if self.date_label:
            date_str = now.strftime("%Y年%m月%d日 %A")
            # 转换英文星期为中文
            weekdays = {
                "Monday": "星期一", "Tuesday": "星期二", "Wednesday": "星期三",
                "Thursday": "星期四", "Friday": "星期五", 
                "Saturday": "星期六", "Sunday": "星期日"
            }
            for en, zh in weekdays.items():
                date_str = date_str.replace(en, zh)
            self.date_label.config(text=date_str)
            
        # 1秒后再次更新
        self.root.after(1000, self.update_time)
        
    def move_to_corner(self):
        """移动到屏幕右下角"""
        # 如果有保存的位置，使用保存的位置
        if self.settings["position_x"] is not None and self.settings["position_y"] is not None:
            self.root.geometry(f"+{self.settings['position_x']}+{self.settings['position_y']}")
            return
            
        # 否则移动到右下角
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        window_width = self.root.winfo_width()
        window_height = self.root.winfo_height()
        
        x = screen_width - window_width - 20
        y = screen_height - window_height - 60
        
        self.root.geometry(f"+{x}+{y}")
        
    def start_drag(self, event):
        """开始拖拽"""
        self.drag_start_x = event.x_root
        self.drag_start_y = event.y_root
        
    def on_drag(self, event):
        """拖拽中"""
        x = self.root.winfo_x() + (event.x_root - self.drag_start_x)
        y = self.root.winfo_y() + (event.y_root - self.drag_start_y)
        self.root.geometry(f"+{x}+{y}")
        self.drag_start_x = event.x_root
        self.drag_start_y = event.y_root
        
        # 保存位置
        self.settings["position_x"] = x
        self.settings["position_y"] = y
        
    def show_context_menu(self, event):
        """显示右键菜单"""
        context_menu = tk.Menu(self.root, tearoff=0)
        context_menu.add_command(label="设置", command=self.show_settings)
        context_menu.add_separator()
        context_menu.add_command(label="置顶/取消置顶", command=self.toggle_topmost)
        context_menu.add_command(label="重置位置", command=self.reset_position)
        context_menu.add_separator()
        context_menu.add_command(label="关于", command=self.show_about)
        context_menu.add_command(label="退出", command=self.quit_app)
        
        try:
            context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            context_menu.grab_release()
            
    def show_settings(self):
        """显示设置窗口"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("设置")
        settings_window.geometry("400x300")
        settings_window.transient(self.root)
        settings_window.grab_set()
        
        # 字体大小
        tk.Label(settings_window, text="字体大小:").grid(row=0, column=0, sticky="w", padx=10, pady=5)
        font_size_var = tk.IntVar(value=self.settings["font_size"])
        font_size_scale = tk.Scale(settings_window, from_=12, to=48, orient="horizontal", variable=font_size_var)
        font_size_scale.grid(row=0, column=1, sticky="ew", padx=10, pady=5)
        
        # 透明度
        tk.Label(settings_window, text="透明度:").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        transparency_var = tk.DoubleVar(value=self.settings["transparency"])
        transparency_scale = tk.Scale(settings_window, from_=0.3, to=1.0, resolution=0.1, orient="horizontal", variable=transparency_var)
        transparency_scale.grid(row=1, column=1, sticky="ew", padx=10, pady=5)
        
        # 显示选项
        show_date_var = tk.BooleanVar(value=self.settings["show_date"])
        tk.Checkbutton(settings_window, text="显示日期", variable=show_date_var).grid(row=2, column=0, columnspan=2, sticky="w", padx=10, pady=5)
        
        show_seconds_var = tk.BooleanVar(value=self.settings["show_seconds"])
        tk.Checkbutton(settings_window, text="显示秒数", variable=show_seconds_var).grid(row=3, column=0, columnspan=2, sticky="w", padx=10, pady=5)
        
        # 颜色选择
        def choose_font_color():
            color = colorchooser.askcolor(color=self.settings["font_color"])[1]
            if color:
                self.settings["font_color"] = color
                
        def choose_bg_color():
            color = colorchooser.askcolor(color=self.settings["bg_color"])[1]
            if color:
                self.settings["bg_color"] = color
                
        tk.Button(settings_window, text="选择字体颜色", command=choose_font_color).grid(row=4, column=0, padx=10, pady=5)
        tk.Button(settings_window, text="选择背景颜色", command=choose_bg_color).grid(row=4, column=1, padx=10, pady=5)
        
        # 确定和取消按钮
        def apply_settings():
            self.settings["font_size"] = font_size_var.get()
            self.settings["transparency"] = transparency_var.get()
            self.settings["show_date"] = show_date_var.get()
            self.settings["show_seconds"] = show_seconds_var.get()
            
            # 应用设置
            self.root.attributes('-alpha', self.settings["transparency"])
            self.save_settings()
            
            # 重新创建界面
            for widget in self.root.winfo_children():
                widget.destroy()
            self.create_widgets()
            
            settings_window.destroy()
            
        tk.Button(settings_window, text="确定", command=apply_settings).grid(row=5, column=0, padx=10, pady=20)
        tk.Button(settings_window, text="取消", command=settings_window.destroy).grid(row=5, column=1, padx=10, pady=20)
        
        settings_window.columnconfigure(1, weight=1)
        
    def toggle_topmost(self):
        """切换置顶状态"""
        current = self.root.attributes('-topmost')
        self.root.attributes('-topmost', not current)
        
    def reset_position(self):
        """重置位置到右下角"""
        self.settings["position_x"] = None
        self.settings["position_y"] = None
        self.move_to_corner()
        
    def show_about(self):
        """显示关于信息"""
        messagebox.showinfo("关于", 
                          "桌面时钟挂件 v1.0\n\n"
                          "使用tkinter开发的跨平台桌面时钟\n"
                          "支持拖拽、设置、透明度调节等功能\n\n"
                          "右键点击可打开菜单")
        
    def quit_app(self):
        """退出应用"""
        self.save_settings()
        self.root.quit()
        
    def run(self):
        """运行应用"""
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.quit_app()


def main():
    """主函数"""
    try:
        clock = DesktopClockTkinter()
        clock.run()
    except Exception as e:
        print(f"程序运行出错: {e}")
        input("按回车键退出...")


if __name__ == "__main__":
    main()