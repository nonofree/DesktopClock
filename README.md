# Windows 桌面壁纸挂件时钟

一个用Python开发的Windows桌面时钟挂件，显示在桌面图标下方，不影响其他程序图标的点击操作。

## 功能特点

- 🕐 **实时时钟显示**：显示当前时间和日期
- 🎨 **透明背景**：半透明设计，不遮挡桌面背景
- 👆 **点击穿透**：不拦截鼠标事件，不影响桌面图标点击
- 📱 **桌面集成**：显示在桌面图标下方，不干扰正常使用
- 🎯 **自动定位**：自动定位到屏幕右下角

## 技术实现

### 核心技术
- **PyQt5**：构建GUI界面
- **Windows API**：实现窗口层级和点击穿透
- **透明窗口**：使用Qt透明属性和Windows层级样式

### 关键特性
1. **窗口层级管理**：使用`Qt.WindowStaysOnBottomHint`保持在底层
2. **点击穿透**：通过`WS_EX_TRANSPARENT`样式实现鼠标事件穿透
3. **透明背景**：使用`Qt.WA_TranslucentBackground`实现透明效果
4. **实时更新**：使用QTimer每秒更新时间显示

## 安装和使用

### 环境要求
- Python 3.7+
- Windows 操作系统
- PyQt5
- pywin32

### 安装依赖
```bash
pip install -r requirements.txt
```

### 运行程序
```bash
python desktop_clock.py
```

## 项目结构
```
desktop-clock/
├── desktop_clock.py           # 基础版时钟 (PyQt5)
├── advanced_desktop_clock.py  # 高级版时钟 (PyQt5 + 系统托盘)
├── tkinter_desktop_clock.py   # 跨平台版时钟 (tkinter)
├── requirements.txt           # PyQt5依赖包列表
├── install_dependencies.py    # 依赖检查和安装脚本
├── test_environment.py        # 环境测试脚本
├── run_clock.bat             # Windows启动脚本
└── README.md                 # 项目说明
```

## 版本说明

项目提供三个版本的桌面时钟：

### 1. 基础版 (`desktop_clock.py`)
- **适用平台**: Windows
- **依赖**: PyQt5, pywin32
- **功能**: 基本时间显示、透明背景、点击穿透
- **特点**: 轻量级，功能简单

### 2. 高级版 (`advanced_desktop_clock.py`)
- **适用平台**: Windows
- **依赖**: PyQt5, pywin32  
- **功能**: 全部基础功能 + 系统托盘 + 设置界面 + 多种自定义选项
- **特点**: 功能丰富，可自定义字体、颜色、位置等

### 3. 跨平台版 (`tkinter_desktop_clock.py`)
- **适用平台**: Windows, Linux, macOS
- **依赖**: tkinter (Python内置)
- **功能**: 基本时间显示、透明效果、拖拽移动、右键设置
- **特点**: 无需额外依赖，跨平台兼容

## 使用说明

### Windows系统 (推荐)
1. **安装依赖**: 运行 `python install_dependencies.py` 检查并安装依赖
2. **启动程序**: 双击 `run_clock.bat` 或运行以下命令
   ```bash
   # 基础版
   python desktop_clock.py
   
   # 高级版 (推荐)
   python advanced_desktop_clock.py
   ```

### 其他系统 (Linux/macOS)
```bash
# 跨平台版
python3 tkinter_desktop_clock.py
```

### 功能特性
- **时钟显示**: 实时显示当前时间和日期
- **透明效果**: 半透明背景，不遮挡桌面
- **点击穿透**: (Windows版本) 不影响桌面图标点击
- **拖拽移动**: (跨平台版本) 可拖拽调整位置
- **系统托盘**: (高级版) 最小化到系统托盘
- **自定义设置**: 字体、颜色、透明度、位置等

## 自定义选项

### 修改时钟位置
在`move_to_corner()`方法中修改x、y坐标：
```python
x = screen_geometry.width() - self.width() - 20   # 距右边距离
y = screen_geometry.height() - self.height() - 50  # 距下边距离
```

### 修改时钟样式
在`init_ui()`方法中修改CSS样式：
```python
self.time_label.setStyleSheet("""
    QLabel {
        color: white;                          # 文字颜色
        background-color: rgba(0, 0, 0, 120);  # 背景颜色和透明度
        border-radius: 10px;                   # 圆角半径
        padding: 10px;                         # 内边距
        border: 2px solid rgba(255, 255, 255, 100);  # 边框
    }
""")
```

### 修改更新频率
在`setup_timer()`方法中修改定时器间隔：
```python
self.timer.start(1000)  # 1000ms = 1秒，可以修改为其他值
```

## 注意事项

1. **管理员权限**：某些Windows系统可能需要管理员权限运行
2. **防火墙**：首次运行时Windows防火墙可能会询问，选择允许
3. **杀毒软件**：某些杀毒软件可能会误报，需要添加信任
4. **性能影响**：程序占用资源很少，对系统性能影响微乎其微

## 故障排除

### 时钟不显示
- 检查是否正确安装了PyQt5和pywin32
- 确认Python版本兼容性
- 检查屏幕分辨率设置

### 点击穿透不工作
- 确认运行在Windows系统上
- 检查是否有足够的系统权限
- 重启程序试试

### 窗口位置不正确
- 检查多显示器设置
- 修改`move_to_corner()`方法中的坐标计算

## 开发者信息

这是一个开源项目，欢迎贡献代码和提出改进建议。

## 许可证

MIT License - 详见LICENSE文件