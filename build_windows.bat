@echo off
REM Windows打包脚本 - 生成exe文件
REM 使用方法: 在Windows系统上双击运行此脚本

echo ========================================
echo 虚拟存储器页面置换算法 - Windows打包脚本
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.6或更高版本
    pause
    exit /b 1
)

echo [1/4] 检查并安装依赖包...
python -m pip install --upgrade pip
python -m pip install pyinstaller

if errorlevel 1 (
    echo [错误] 依赖包安装失败
    pause
    exit /b 1
)

echo.
echo [2/4] 清理旧的构建文件...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist *.spec del /q *.spec

echo.
echo [3/4] 开始打包...
pyinstaller --name="页面置换算法演示系统" ^
    --onefile ^
    --windowed ^
    --icon=NONE ^
    --add-data "algorithms;algorithms" ^
    --add-data "gui;gui" ^
    --hidden-import=tkinter ^
    --hidden-import=tkinter.ttk ^
    --hidden-import=tkinter.messagebox ^
    --hidden-import=tkinter.scrolledtext ^
    --clean ^
    main.py

if errorlevel 1 (
    echo [错误] 打包失败
    pause
    exit /b 1
)

echo.
echo [4/4] 打包完成！
echo.
echo 可执行文件位置: dist\页面置换算法演示系统.exe
echo.
echo 提示: 如果程序无法运行，可能需要安装Visual C++ Redistributable
echo.

pause

