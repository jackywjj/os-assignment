"""
GUI主窗口类
"""

import tkinter as tk
from .components import create_gui_components
from .handlers import GUIHandlers


class PageReplacementGUI:
    """页面置换算法GUI主界面"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("虚拟存储器页面置换算法演示系统")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # 算法实例和页面序列
        self.algorithm = None
        self.page_sequence = []
        
        # 创建GUI组件
        self.widgets = create_gui_components(self.root)
        
        # 创建事件处理器
        self.handlers = GUIHandlers(self)
    
    def get_widget(self, name):
        """获取指定名称的组件"""
        return self.widgets.get(name)


def main():
    """主函数"""
    root = tk.Tk()
    app = PageReplacementGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

