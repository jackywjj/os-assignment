"""
GUI事件处理模块
处理所有用户交互事件
"""

import tkinter as tk
from tkinter import messagebox
from algorithms import FIFOAlgorithm, LRUAlgorithm, OPTAlgorithm, generate_random_sequence


class GUIHandlers:
    """GUI事件处理器"""
    
    def __init__(self, gui_app):
        """
        初始化事件处理器
        :param gui_app: GUI主窗口实例
        """
        self.app = gui_app
        self._bind_events()
    
    def _bind_events(self):
        """绑定事件处理函数"""
        widgets = self.app.widgets
        
        # 绑定按钮事件
        widgets['buttons'].generate_btn.config(command=self.generate_sequence)
        widgets['buttons'].execute_btn.config(command=self.execute_algorithm)
        widgets['buttons'].clear_btn.config(command=self.clear_results)
    
    def generate_sequence(self):
        """生成随机页面序列"""
        try:
            config = self.app.widgets['config']
            length = int(config.sequence_length_var.get())
            page_min = int(config.page_min_var.get())
            page_max = int(config.page_max_var.get())
            
            if length <= 0:
                messagebox.showerror("错误", "序列长度必须大于0")
                return
            
            if page_min > page_max:
                messagebox.showerror("错误", "页面范围最小值不能大于最大值")
                return
            
            self.app.page_sequence = generate_random_sequence(length, (page_min, page_max))
            
            # 显示序列
            result = self.app.widgets['result']
            result.left_frame.sequence_text.delete(1.0, tk.END)
            sequence_str = " ".join(map(str, self.app.page_sequence))
            result.left_frame.sequence_text.insert(1.0, sequence_str)
            
            messagebox.showinfo("成功", f"已生成长度为 {length} 的随机页面序列")
            
        except ValueError:
            messagebox.showerror("错误", "请输入有效的数字")
    
    def execute_algorithm(self):
        """执行选定的算法"""
        if not self.app.page_sequence:
            messagebox.showwarning("警告", "请先生成页面序列")
            return
        
        try:
            config = self.app.widgets['config']
            frame_count = int(config.frame_count_var.get())
            if frame_count <= 0:
                messagebox.showerror("错误", "内存帧数必须大于0")
                return
            
            algorithm_name = config.algorithm_var.get()
            
            # 创建算法实例
            if algorithm_name == "FIFO":
                self.app.algorithm = FIFOAlgorithm(frame_count)
            elif algorithm_name == "LRU":
                self.app.algorithm = LRUAlgorithm(frame_count)
            elif algorithm_name == "OPT":
                self.app.algorithm = OPTAlgorithm(frame_count, self.app.page_sequence.copy())
            
            # 执行算法
            result = self.app.widgets['result']
            process_text = result.right_frame.process_text
            process_text.delete(1.0, tk.END)
            process_text.insert(tk.END, f"执行 {algorithm_name} 算法\n")
            process_text.insert(tk.END, f"内存帧数: {frame_count}\n")
            process_text.insert(tk.END, f"页面序列: {' '.join(map(str, self.app.page_sequence))}\n")
            process_text.insert(tk.END, "=" * 60 + "\n\n")
            
            # 逐页访问
            for i, page in enumerate(self.app.page_sequence, 1):
                is_hit, memory_state, replaced_page = self.app.algorithm.access_page(page)
                
                # 格式化显示
                status = "命中" if is_hit else "缺页"
                memory_str = " ".join(map(str, memory_state)) if memory_state else "空"
                
                line = f"步骤 {i:2d}: 访问页面 {page:2d} -> {status:4s} | "
                line += f"内存: [{memory_str:20s}]"
                
                if replaced_page is not None:
                    line += f" | 替换: {replaced_page}"
                
                line += "\n"
                process_text.insert(tk.END, line)
            
            # 显示统计信息
            process_text.insert(tk.END, "\n" + "=" * 60 + "\n")
            process_text.insert(tk.END, "执行结果统计:\n")
            process_text.insert(tk.END, f"总访问次数: {len(self.app.page_sequence)}\n")
            process_text.insert(tk.END, f"命中次数: {self.app.algorithm.page_hits}\n")
            process_text.insert(tk.END, f"缺页次数: {self.app.algorithm.page_faults}\n")
            process_text.insert(tk.END, f"命中率: {self.app.algorithm.get_hit_rate():.2f}%\n")
            process_text.insert(tk.END, f"缺页率: {self.app.algorithm.get_fault_rate():.2f}%\n")
            
            # 更新统计标签
            stats_text = f"算法: {algorithm_name} | "
            stats_text += f"命中率: {self.app.algorithm.get_hit_rate():.2f}% | "
            stats_text += f"缺页率: {self.app.algorithm.get_fault_rate():.2f}% | "
            stats_text += f"命中: {self.app.algorithm.page_hits} | "
            stats_text += f"缺页: {self.app.algorithm.page_faults}"
            result.left_frame.stats_label.config(text=stats_text)
            
            # 滚动到顶部
            process_text.see(1.0)
            
        except ValueError:
            messagebox.showerror("错误", "请输入有效的数字")
        except Exception as e:
            messagebox.showerror("错误", f"执行算法时发生错误: {str(e)}")
    
    def clear_results(self):
        """清空结果显示"""
        result = self.app.widgets['result']
        result.right_frame.process_text.delete(1.0, tk.END)
        result.left_frame.stats_label.config(text="")

