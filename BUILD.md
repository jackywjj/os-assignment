# 打包说明文档

本文档说明如何将虚拟存储器页面置换算法演示系统打包成可执行文件。

## 打包方式

### 方式一：使用自动化脚本（推荐）

#### Windows系统

1. 双击运行 `build_windows.bat` 文件
2. 等待打包完成
3. 可执行文件位于 `dist\页面置换算法演示系统.exe`

#### macOS系统

1. 打开终端，进入项目目录
2. 运行以下命令：
```bash
chmod +x build_macos.sh
./build_macos.sh
```
3. 可执行文件位于 `dist/页面置换算法演示系统`

#### 跨平台Python脚本

使用Python脚本可以自动检测操作系统：

```bash
python build.py
```

### 方式二：手动使用PyInstaller

#### 1. 安装PyInstaller

```bash
pip install pyinstaller
```

#### 2. 执行打包命令

**Windows:**
```bash
pyinstaller --name="页面置换算法演示系统" --onefile --windowed --add-data "algorithms;algorithms" --add-data "gui;gui" --hidden-import=tkinter --hidden-import=tkinter.ttk --hidden-import=tkinter.messagebox --hidden-import=tkinter.scrolledtext --clean main.py
```

**macOS/Linux:**
```bash
pyinstaller --name="页面置换算法演示系统" --onefile --windowed --add-data "algorithms:algorithms" --add-data "gui:gui" --hidden-import=tkinter --hidden-import=tkinter.ttk --hidden-import=tkinter.messagebox --hidden-import=tkinter.scrolledtext --clean main.py
```

#### 3. 使用spec文件（可选）

如果已经生成了 `pyinstaller.spec` 文件，可以直接使用：

```bash
pyinstaller pyinstaller.spec
```

## 打包参数说明

- `--name`: 指定生成的可执行文件名称
- `--onefile`: 打包成单个可执行文件
- `--windowed`: 不显示控制台窗口（GUI程序）
- `--add-data`: 添加数据文件或目录
- `--hidden-import`: 显式导入隐藏的模块
- `--clean`: 清理临时文件

## 常见问题

### Windows系统

1. **缺少Visual C++ Redistributable**
   - 如果程序无法运行，请安装 [Visual C++ Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe)

2. **杀毒软件误报**
   - PyInstaller打包的程序可能被误报为病毒，请添加信任

3. **文件路径问题**
   - 确保在项目根目录执行打包命令

### macOS系统

1. **无法打开应用**
   - 首次运行可能需要在"系统偏好设置 > 安全性与隐私"中允许运行
   - 或者使用命令：`xattr -cr dist/页面置换算法演示系统`

2. **权限问题**
   - 确保打包后的文件有执行权限：`chmod +x dist/页面置换算法演示系统`

3. **代码签名**
   - 如果要分发应用，建议进行代码签名

## 文件大小优化

如果生成的文件过大，可以尝试：

1. 使用 `--exclude-module` 排除不需要的模块
2. 使用 `UPX` 压缩（已默认启用）
3. 检查是否有不必要的依赖

## 测试打包结果

打包完成后，建议：

1. 在打包的机器上测试运行
2. 在没有Python环境的机器上测试
3. 测试所有功能是否正常

## 目录结构

打包后的目录结构：

```
assignment/
├── build/              # 临时构建文件（可删除）
├── dist/               # 打包结果
│   └── 页面置换算法演示系统(.exe)  # 可执行文件
├── *.spec              # PyInstaller配置文件
└── ...
```

## 注意事项

1. 打包前确保所有依赖都已安装
2. 打包过程可能需要几分钟时间
3. 首次打包会下载PyInstaller的bootloader
4. 建议在干净的虚拟环境中打包，避免包含不必要的依赖

