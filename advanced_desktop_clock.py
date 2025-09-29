#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
高级Windows桌面壁纸挂件时钟
增强功能版本，包含更多自定义选项和功能
"""

import sys
import json
import os
import ctypes
from ctypes import wintypes
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QVBoxLayout, 
                           QHBoxLayout, QSystemTrayIcon, QMenu, QAction,
                           QColorDialog, QSpinBox, QDialog, QFormLayout,
                           QPushButton, QCheckBox, QComboBox, QSlider)
from PyQt5.QtCore import Qt, QTimer, QDateTime, QSettings, pyqtSignal
from PyQt5.QtGui import QFont, QPalette, QColor, QPainter, QBrush, QIcon, QPixmap

# Windows API 常量
GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x80000
WS_EX_TRANSPARENT = 0x20
WS_EX_TOOLWINDOW = 0x80

class SettingsDialog(QDialog):
    """设置对话框"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("时钟设置")
        self.setModal(True)
        self.setup_ui()
        
    def setup_ui(self):
        """设置UI"""
        layout = QFormLayout()
        
        # 字体大小设置
        self.font_size_spin = QSpinBox()
        self.font_size_spin.setRange(12, 72)
        self.font_size_spin.setValue(28)
        layout.addRow("字体大小:", self.font_size_spin)
        
        # 透明度设置
        self.opacity_slider = QSlider(Qt.Horizontal)
        self.opacity_slider.setRange(30, 255)
        self.opacity_slider.setValue(120)
        layout.addRow("背景透明度:", self.opacity_slider)
        
        # 颜色设置
        self.color_button = QPushButton("选择文字颜色")
        self.color_button.clicked.connect(self.choose_color)
        self.text_color = QColor(255, 255, 255)
        layout.addRow("文字颜色:", self.color_button)
        
        # 显示日期选项
        self.show_date_check = QCheckBox()
        self.show_date_check.setChecked(True)
        layout.addRow("显示日期:", self.show_date_check)
        
        # 显示秒数选项
        self.show_seconds_check = QCheckBox()
        self.show_seconds_check.setChecked(True)
        layout.addRow("显示秒数:", self.show_seconds_check)
        
        # 时间格式
        self.time_format_combo = QComboBox()
        self.time_format_combo.addItems(["24小时制", "12小时制"])
        layout.addRow("时间格式:", self.time_format_combo)
        
        # 位置设置
        self.position_combo = QComboBox()
        self.position_combo.addItems(["右下角", "左下角", "右上角", "左上角", "居中"])
        layout.addRow("位置:", self.position_combo)
        
        # 按钮
        button_layout = QHBoxLayout()
        ok_button = QPushButton("确定")
        cancel_button = QPushButton("取消")
        ok_button.clicked.connect(self.accept)
        cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(ok_button)
        button_layout.addWidget(cancel_button)
        
        layout.addRow(button_layout)
        self.setLayout(layout)
        
    def choose_color(self):
        """选择颜色"""
        color = QColorDialog.getColor(self.text_color, self)
        if color.isValid():
            self.text_color = color
            self.color_button.setStyleSheet(f"background-color: {color.name()}")


class AdvancedDesktopClock(QWidget):
    """高级桌面时钟挂件类"""
    
    def __init__(self):
        super().__init__()
        self.settings = QSettings("DesktopClock", "Settings")
        self.load_settings()
        self.init_ui()
        self.setup_timer()
        self.setup_window_properties()
        self.setup_system_tray()
        
    def load_settings(self):
        """加载设置"""
        self.font_size = int(self.settings.value("font_size", 28))
        self.opacity = int(self.settings.value("opacity", 120))
        self.text_color = QColor(self.settings.value("text_color", "#FFFFFF"))
        self.show_date = self.settings.value("show_date", True, type=bool)
        self.show_seconds = self.settings.value("show_seconds", True, type=bool)
        self.time_format_24h = self.settings.value("time_format_24h", True, type=bool)
        self.position = self.settings.value("position", "右下角")
        
    def save_settings(self):
        """保存设置"""
        self.settings.setValue("font_size", self.font_size)
        self.settings.setValue("opacity", self.opacity)
        self.settings.setValue("text_color", self.text_color.name())
        self.settings.setValue("show_date", self.show_date)
        self.settings.setValue("show_seconds", self.show_seconds)
        self.settings.setValue("time_format_24h", self.time_format_24h)
        self.settings.setValue("position", self.position)
        
    def init_ui(self):
        """初始化用户界面"""
        # 设置窗口基本属性
        self.setWindowTitle("高级桌面时钟挂件")
        
        # 动态计算窗口大小
        base_width = max(300, self.font_size * 8)
        base_height = self.font_size * 2 + 40
        if self.show_date:
            base_height += self.font_size // 2 + 20
            
        self.setFixedSize(base_width, base_height)
        
        # 设置窗口标志
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.Tool |
            Qt.WindowStaysOnBottomHint
        )
        
        # 设置窗口属性
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WA_TransparentForMouseEvents, True)
        
        # 创建布局和控件
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)
        
        # 时间显示标签
        self.time_label = QLabel()
        self.time_label.setAlignment(Qt.AlignCenter)
        self.update_time_label_style()
        
        # 日期显示标签
        self.date_label = QLabel()
        self.date_label.setAlignment(Qt.AlignCenter)
        self.update_date_label_style()
        
        layout.addWidget(self.time_label)
        if self.show_date:
            layout.addWidget(self.date_label)
            
        self.setLayout(layout)
        
        # 设置窗口位置
        self.move_to_position()
        
    def update_time_label_style(self):
        """更新时间标签样式"""
        self.time_label.setFont(QFont("Arial", self.font_size, QFont.Bold))
        self.time_label.setStyleSheet(f"""
            QLabel {{
                color: {self.text_color.name()};
                background-color: rgba(0, 0, 0, {self.opacity});
                border-radius: {self.font_size // 3}px;
                padding: {self.font_size // 3}px;
                border: 2px solid rgba(255, 255, 255, {min(100, self.opacity)});
            }}
        """)
        
    def update_date_label_style(self):
        """更新日期标签样式"""
        date_font_size = max(12, self.font_size // 2)
        self.date_label.setFont(QFont("Arial", date_font_size))
        self.date_label.setStyleSheet(f"""
            QLabel {{
                color: {self.text_color.name()};
                background-color: rgba(0, 0, 0, {max(80, self.opacity - 40)});
                border-radius: {date_font_size // 2}px;
                padding: {date_font_size // 3}px;
                border: 1px solid rgba(255, 255, 255, {min(80, self.opacity)});
            }}
        """)
        
    def setup_timer(self):
        """设置定时器更新时间"""
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()
        
    def update_time(self):
        """更新时间显示"""
        current_time = QDateTime.currentDateTime()
        
        # 时间格式
        if self.time_format_24h:
            if self.show_seconds:
                time_format = "hh:mm:ss"
            else:
                time_format = "hh:mm"
        else:
            if self.show_seconds:
                time_format = "h:mm:ss AP"
            else:
                time_format = "h:mm AP"
                
        time_str = current_time.toString(time_format)
        self.time_label.setText(time_str)
        
        # 日期格式
        if self.show_date:
            date_str = current_time.toString("yyyy年MM月dd日 dddd")
            self.date_label.setText(date_str)
            self.date_label.setVisible(True)
        else:
            self.date_label.setVisible(False)
            
    def move_to_position(self):
        """根据设置移动窗口到指定位置"""
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        
        margin = 20
        
        if self.position == "右下角":
            x = screen_geometry.width() - self.width() - margin
            y = screen_geometry.height() - self.height() - margin
        elif self.position == "左下角":
            x = margin
            y = screen_geometry.height() - self.height() - margin
        elif self.position == "右上角":
            x = screen_geometry.width() - self.width() - margin
            y = margin
        elif self.position == "左上角":
            x = margin
            y = margin
        elif self.position == "居中":
            x = (screen_geometry.width() - self.width()) // 2
            y = (screen_geometry.height() - self.height()) // 2
        else:
            x = screen_geometry.width() - self.width() - margin
            y = screen_geometry.height() - self.height() - margin
            
        self.move(x, y)
        
    def setup_window_properties(self):
        """设置Windows特定的窗口属性"""
        try:
            hwnd = int(self.winId())
            user32 = ctypes.windll.user32
            
            ex_style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
            new_ex_style = ex_style | WS_EX_LAYERED | WS_EX_TRANSPARENT | WS_EX_TOOLWINDOW
            user32.SetWindowLongW(hwnd, GWL_EXSTYLE, new_ex_style)
            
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
            
    def setup_system_tray(self):
        """设置系统托盘"""
        if QSystemTrayIcon.isSystemTrayAvailable():
            # 创建托盘图标
            self.tray_icon = QSystemTrayIcon(self)
            
            # 创建一个简单的图标
            pixmap = QPixmap(16, 16)
            pixmap.fill(QColor(0, 120, 215))
            self.tray_icon.setIcon(QIcon(pixmap))
            
            # 创建托盘菜单
            tray_menu = QMenu()
            
            settings_action = QAction("设置", self)
            settings_action.triggered.connect(self.show_settings)
            tray_menu.addAction(settings_action)
            
            tray_menu.addSeparator()
            
            quit_action = QAction("退出", self)
            quit_action.triggered.connect(QApplication.quit)
            tray_menu.addAction(quit_action)
            
            self.tray_icon.setContextMenu(tray_menu)
            self.tray_icon.show()
            
            # 托盘图标提示
            self.tray_icon.setToolTip("桌面时钟挂件")
            
    def show_settings(self):
        """显示设置对话框"""
        dialog = SettingsDialog(self)
        
        # 设置当前值
        dialog.font_size_spin.setValue(self.font_size)
        dialog.opacity_slider.setValue(self.opacity)
        dialog.text_color = self.text_color
        dialog.color_button.setStyleSheet(f"background-color: {self.text_color.name()}")
        dialog.show_date_check.setChecked(self.show_date)
        dialog.show_seconds_check.setChecked(self.show_seconds)
        dialog.time_format_combo.setCurrentIndex(0 if self.time_format_24h else 1)
        
        positions = ["右下角", "左下角", "右上角", "左上角", "居中"]
        dialog.position_combo.setCurrentIndex(positions.index(self.position))
        
        if dialog.exec_() == QDialog.Accepted:
            # 应用新设置
            self.font_size = dialog.font_size_spin.value()
            self.opacity = dialog.opacity_slider.value()
            self.text_color = dialog.text_color
            self.show_date = dialog.show_date_check.isChecked()
            self.show_seconds = dialog.show_seconds_check.isChecked()
            self.time_format_24h = dialog.time_format_combo.currentIndex() == 0
            self.position = positions[dialog.position_combo.currentIndex()]
            
            # 保存设置
            self.save_settings()
            
            # 重新初始化UI
            self.init_ui()
            self.setup_window_properties()
            
    def paintEvent(self, event):
        """自定义绘制事件"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setBrush(QBrush(QColor(0, 0, 0, 0)))
        painter.drawRect(self.rect())


def main():
    """主函数"""
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    
    # 设置应用程序信息
    app.setApplicationName("高级桌面时钟")
    app.setApplicationVersion("2.0")
    app.setOrganizationName("DesktopClock")
    
    clock = AdvancedDesktopClock()
    clock.show()
    
    try:
        sys.exit(app.exec_())
    except KeyboardInterrupt:
        print("程序被用户中断")
        sys.exit(0)


if __name__ == "__main__":
    main()