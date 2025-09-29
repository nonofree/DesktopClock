#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Windows桌面壁纸挂件时钟
实现功能：
1. 显示在桌面图标下方
2. 透明背景
3. 点击穿透，不影响其他程序图标点击
4. 实时显示时间
"""

import sys
import time
import ctypes
from ctypes import wintypes
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt, QTimer, QDateTime, pyqtSignal
from PyQt5.QtGui import QFont, QPalette, QColor, QPainter, QBrush

# Windows API 常量
GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x80000
WS_EX_TRANSPARENT = 0x20
WS_EX_TOOLWINDOW = 0x80

class DesktopClock(QWidget):
    """桌面时钟挂件类"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_timer()
        self.setup_window_properties()
        
    def init_ui(self):
        """初始化用户界面"""
        # 设置窗口基本属性
        self.setWindowTitle("桌面时钟挂件")
        self.setFixedSize(300, 120)
        
        # 设置窗口标志：无边框、工具窗口、保持在底层
        self.setWindowFlags(
            Qt.FramelessWindowHint |           # 无边框
            Qt.Tool |                          # 工具窗口
            Qt.WindowStaysOnBottomHint         # 保持在底层
        )
        
        # 设置窗口属性：透明背景、鼠标事件穿透
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WA_TransparentForMouseEvents, True)
        
        # 创建布局和控件
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)
        
        # 时间显示标签
        self.time_label = QLabel()
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setFont(QFont("Arial", 28, QFont.Bold))
        self.time_label.setStyleSheet("""
            QLabel {
                color: white;
                background-color: rgba(0, 0, 0, 120);
                border-radius: 10px;
                padding: 10px;
                border: 2px solid rgba(255, 255, 255, 100);
            }
        """)
        
        # 日期显示标签
        self.date_label = QLabel()
        self.date_label.setAlignment(Qt.AlignCenter)
        self.date_label.setFont(QFont("Arial", 14))
        self.date_label.setStyleSheet("""
            QLabel {
                color: white;
                background-color: rgba(0, 0, 0, 80);
                border-radius: 8px;
                padding: 5px;
                border: 1px solid rgba(255, 255, 255, 80);
            }
        """)
        
        layout.addWidget(self.time_label)
        layout.addWidget(self.date_label)
        self.setLayout(layout)
        
        # 设置窗口位置（右下角）
        self.move_to_corner()
        
    def setup_timer(self):
        """设置定时器更新时间"""
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)  # 每秒更新一次
        self.update_time()  # 立即更新一次
        
    def update_time(self):
        """更新时间显示"""
        current_time = QDateTime.currentDateTime()
        time_str = current_time.toString("hh:mm:ss")
        date_str = current_time.toString("yyyy年MM月dd日 dddd")
        
        self.time_label.setText(time_str)
        self.date_label.setText(date_str)
        
    def move_to_corner(self):
        """将窗口移动到屏幕右下角"""
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        
        # 计算位置：右下角，留出一些边距
        x = screen_geometry.width() - self.width() - 20
        y = screen_geometry.height() - self.height() - 50
        
        self.move(x, y)
        
    def setup_window_properties(self):
        """设置Windows特定的窗口属性"""
        try:
            # 获取窗口句柄
            hwnd = int(self.winId())
            
            # 设置窗口扩展样式，实现点击穿透
            user32 = ctypes.windll.user32
            
            # 获取当前扩展样式
            ex_style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
            
            # 添加透明和工具窗口样式
            new_ex_style = ex_style | WS_EX_LAYERED | WS_EX_TRANSPARENT | WS_EX_TOOLWINDOW
            
            # 设置新的扩展样式
            user32.SetWindowLongW(hwnd, GWL_EXSTYLE, new_ex_style)
            
            # 设置窗口层级为最底层
            HWND_BOTTOM = 1
            SWP_NOMOVE = 0x0002
            SWP_NOSIZE = 0x0001
            SWP_NOACTIVATE = 0x0010
            
            user32.SetWindowPos(
                hwnd, HWND_BOTTOM, 0, 0, 0, 0,
                SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE
            )
            
        except Exception as e:
            print(f"设置窗口属性时出错: {e}")
            
    def paintEvent(self, event):
        """自定义绘制事件，确保透明背景"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # 绘制半透明背景
        painter.setBrush(QBrush(QColor(0, 0, 0, 0)))
        painter.drawRect(self.rect())


def main():
    """主函数"""
    # 创建应用程序
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)  # 防止关闭最后一个窗口时退出
    
    # 创建并显示时钟
    clock = DesktopClock()
    clock.show()
    
    # 启动事件循环
    try:
        sys.exit(app.exec_())
    except KeyboardInterrupt:
        print("程序被用户中断")
        sys.exit(0)


if __name__ == "__main__":
    main()