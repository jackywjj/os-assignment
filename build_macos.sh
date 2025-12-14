#!/bin/bash
# macOS打包脚本 - 生成可执行二进制文件
# 使用方法: chmod +x build_macos.sh && ./build_macos.sh

set -e  # 遇到错误立即退出

echo "========================================"
echo "虚拟存储器页面置换算法 - macOS打包脚本"
echo "========================================"
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未找到Python3，请先安装Python 3.6或更高版本"
    exit 1
fi

echo "[1/4] 检查并安装依赖包..."
python3 -m pip install --upgrade pip
python3 -m pip install pyinstaller

if [ $? -ne 0 ]; then
    echo "[错误] 依赖包安装失败"
    exit 1
fi

echo ""
echo "[2/4] 清理旧的构建文件..."
rm -rf build dist *.spec

echo ""
echo "[3/4] 开始打包..."
pyinstaller --name="页面置换算法演示系统" \
    --onefile \
    --windowed \
    --add-data "algorithms:algorithms" \
    --add-data "gui:gui" \
    --hidden-import=tkinter \
    --hidden-import=tkinter.ttk \
    --hidden-import=tkinter.messagebox \
    --hidden-import=tkinter.scrolledtext \
    --clean \
    main.py

if [ $? -ne 0 ]; then
    echo "[错误] 打包失败"
    exit 1
fi

echo ""
echo "[4/4] 打包完成！"
echo ""
echo "可执行文件位置: dist/页面置换算法演示系统"
echo ""
echo "提示: 如果程序无法运行，可能需要设置执行权限:"
echo "      chmod +x dist/页面置换算法演示系统"
echo ""

