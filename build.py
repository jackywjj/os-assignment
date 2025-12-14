#!/usr/bin/env python3
"""
跨平台打包脚本
自动检测操作系统并执行相应的打包命令
"""

import os
import sys
import subprocess
import platform
import shutil


def check_python_version():
    """检查Python版本"""
    if sys.version_info < (3, 6):
        print("[错误] 需要Python 3.6或更高版本")
        sys.exit(1)
    print(f"[信息] Python版本: {sys.version}")


def install_dependencies():
    """安装打包依赖"""
    print("\n[1/5] 检查并安装依赖包...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("[成功] 依赖包安装完成")
    except subprocess.CalledProcessError:
        print("[错误] 依赖包安装失败")
        sys.exit(1)


def clean_build_files():
    """清理旧的构建文件"""
    print("\n[2/5] 清理旧的构建文件...")
    dirs_to_remove = ['build', 'dist', '__pycache__']
    files_to_remove = ['*.spec']
    
    for dir_name in dirs_to_remove:
        if os.path.exists(dir_name):
            if os.path.isdir(dir_name):
                shutil.rmtree(dir_name)
                print(f"  已删除目录: {dir_name}")
            else:
                os.remove(dir_name)
                print(f"  已删除文件: {dir_name}")
    
    # 清理spec文件
    for spec_file in os.listdir('.'):
        if spec_file.endswith('.spec'):
            os.remove(spec_file)
            print(f"  已删除文件: {spec_file}")


def build_executable():
    """执行打包"""
    print("\n[3/5] 开始打包...")
    
    system = platform.system()
    app_name = "页面置换算法演示系统"
    
    # 构建PyInstaller命令
    cmd = [
        "pyinstaller",
        "--name", app_name,
        "--onefile",
        "--windowed",
        "--add-data", f"algorithms{os.pathsep}algorithms",
        "--add-data", f"gui{os.pathsep}gui",
        "--hidden-import=tkinter",
        "--hidden-import=tkinter.ttk",
        "--hidden-import=tkinter.messagebox",
        "--hidden-import=tkinter.scrolledtext",
        "--clean",
        "main.py"
    ]
    
    # Windows系统添加图标选项（如果有的话）
    if system == "Windows":
        # 可以在这里添加图标文件路径
        pass
    
    try:
        subprocess.check_call(cmd)
        print("[成功] 打包完成")
    except subprocess.CalledProcessError:
        print("[错误] 打包失败")
        sys.exit(1)


def show_result():
    """显示打包结果"""
    print("\n[4/5] 打包结果:")
    system = platform.system()
    app_name = "页面置换算法演示系统"
    
    if system == "Windows":
        exe_path = os.path.join("dist", f"{app_name}.exe")
        if os.path.exists(exe_path):
            size = os.path.getsize(exe_path) / (1024 * 1024)  # MB
            print(f"  可执行文件: {exe_path}")
            print(f"  文件大小: {size:.2f} MB")
        else:
            print(f"  [警告] 未找到可执行文件: {exe_path}")
    else:
        exe_path = os.path.join("dist", app_name)
        if os.path.exists(exe_path):
            size = os.path.getsize(exe_path) / (1024 * 1024)  # MB
            print(f"  可执行文件: {exe_path}")
            print(f"  文件大小: {size:.2f} MB")
            # 设置执行权限
            os.chmod(exe_path, 0o755)
            print("  已设置执行权限")
        else:
            print(f"  [警告] 未找到可执行文件: {exe_path}")
    
    print("\n[5/5] 打包流程完成！")
    print("\n提示:")
    if system == "Windows":
        print("  - 如果程序无法运行，可能需要安装Visual C++ Redistributable")
        print("  - 某些杀毒软件可能会误报，请添加信任")
    else:
        print("  - 如果程序无法运行，请检查执行权限")
        print("  - macOS可能需要允许未签名的应用程序运行")


def main():
    """主函数"""
    print("=" * 50)
    print("虚拟存储器页面置换算法 - 跨平台打包脚本")
    print("=" * 50)
    
    check_python_version()
    install_dependencies()
    clean_build_files()
    build_executable()
    show_result()


if __name__ == "__main__":
    main()

