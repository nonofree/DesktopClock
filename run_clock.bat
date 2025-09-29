@echo off
REM Windows桌面时钟启动脚本
REM 确保以管理员权限运行以获得最佳兼容性

echo 正在启动桌面时钟挂件...
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未检测到Python，请先安装Python 3.7+
    pause
    exit /b 1
)

REM 检查依赖包
echo 检查依赖包...
pip show PyQt5 >nul 2>&1
if errorlevel 1 (
    echo 正在安装PyQt5...
    pip install PyQt5==5.15.9
)

pip show pywin32 >nul 2>&1
if errorlevel 1 (
    echo 正在安装pywin32...
    pip install pywin32==306
)

echo.
echo 启动选项：
echo 1. 基础版时钟 (desktop_clock.py)
echo 2. 高级版时钟 (advanced_desktop_clock.py)
echo.
set /p choice=请选择版本 (1 或 2, 默认为 2): 

if "%choice%"=="1" (
    echo 正在启动基础版时钟...
    python desktop_clock.py
) else (
    echo 正在启动高级版时钟...
    python advanced_desktop_clock.py
)

if errorlevel 1 (
    echo.
    echo 程序启动失败，请检查错误信息
    pause
)