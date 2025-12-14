"""
GUI组件创建模块
负责创建和布局所有GUI组件
"""

import tkinter as tk
from tkinter import ttk, scrolledtext


def create_gui_components(root):
    """
    创建所有GUI组件
    :param root: 根窗口
    :return: 组件字典
    """
    widgets = {}
    
    # 主框架
    main_frame = ttk.Frame(root, padding="10")
    main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    # 配置网格权重
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)
    main_frame.columnconfigure(1, weight=1)
    main_frame.rowconfigure(3, weight=1)
    
    # 标题
    title_label = ttk.Label(main_frame, text="虚拟存储器页面置换算法演示系统", 
                           font=("Arial", 16, "bold"))
    title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
    
    # 参数配置区域
    config_frame = create_config_frame(main_frame)
    config_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
    widgets['config'] = config_frame
    
    # 按钮区域
    button_frame = create_button_frame(main_frame)
    button_frame.grid(row=2, column=0, columnspan=3, pady=10)
    widgets['buttons'] = button_frame
    
    # 结果显示区域
    result_frame = create_result_frame(main_frame)
    result_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
    widgets['result'] = result_frame
    
    return widgets


def create_config_frame(parent):
    """创建参数配置框架"""
    config_frame = ttk.LabelFrame(parent, text="参数配置", padding="10")
    
    # 算法选择
    ttk.Label(config_frame, text="选择算法:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
    algorithm_var = tk.StringVar(value="FIFO")
    algorithm_combo = ttk.Combobox(config_frame, textvariable=algorithm_var, 
                                  values=["FIFO", "LRU", "OPT"], state="readonly", width=15)
    algorithm_combo.grid(row=0, column=1, padx=5, pady=5, sticky=tk.W)
    config_frame.algorithm_var = algorithm_var
    
    # 内存帧数
    ttk.Label(config_frame, text="内存帧数:").grid(row=0, column=2, padx=5, pady=5, sticky=tk.W)
    frame_count_var = tk.StringVar(value="3")
    frame_count_entry = ttk.Entry(config_frame, textvariable=frame_count_var, width=10)
    frame_count_entry.grid(row=0, column=3, padx=5, pady=5, sticky=tk.W)
    config_frame.frame_count_var = frame_count_var
    
    # 序列长度
    ttk.Label(config_frame, text="序列长度:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
    sequence_length_var = tk.StringVar(value="20")
    sequence_length_entry = ttk.Entry(config_frame, textvariable=sequence_length_var, width=10)
    sequence_length_entry.grid(row=1, column=1, padx=5, pady=5, sticky=tk.W)
    config_frame.sequence_length_var = sequence_length_var
    
    # 页面范围
    ttk.Label(config_frame, text="页面范围:").grid(row=1, column=2, padx=5, pady=5, sticky=tk.W)
    range_frame = ttk.Frame(config_frame)
    range_frame.grid(row=1, column=3, padx=5, pady=5, sticky=tk.W)
    page_min_var = tk.StringVar(value="0")
    page_max_var = tk.StringVar(value="9")
    ttk.Entry(range_frame, textvariable=page_min_var, width=5).pack(side=tk.LEFT)
    ttk.Label(range_frame, text=" ~ ").pack(side=tk.LEFT)
    ttk.Entry(range_frame, textvariable=page_max_var, width=5).pack(side=tk.LEFT)
    config_frame.page_min_var = page_min_var
    config_frame.page_max_var = page_max_var
    
    return config_frame


def create_button_frame(parent):
    """创建按钮框架"""
    button_frame = ttk.Frame(parent)
    
    generate_btn = ttk.Button(button_frame, text="生成随机序列")
    generate_btn.pack(side=tk.LEFT, padx=5)
    button_frame.generate_btn = generate_btn
    
    execute_btn = ttk.Button(button_frame, text="执行算法")
    execute_btn.pack(side=tk.LEFT, padx=5)
    button_frame.execute_btn = execute_btn
    
    clear_btn = ttk.Button(button_frame, text="清空结果")
    clear_btn.pack(side=tk.LEFT, padx=5)
    button_frame.clear_btn = clear_btn
    
    return button_frame


def create_result_frame(parent):
    """创建结果显示框架"""
    result_frame = ttk.Frame(parent)
    result_frame.columnconfigure(0, weight=1)
    result_frame.rowconfigure(0, weight=1)
    
    # 左侧：序列和统计信息
    left_frame = create_left_result_frame(result_frame)
    left_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
    result_frame.left_frame = left_frame
    
    # 右侧：详细过程
    right_frame = create_right_result_frame(result_frame)
    right_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
    result_frame.right_frame = right_frame
    
    # 配置结果框架的网格权重
    result_frame.columnconfigure(0, weight=1)
    result_frame.columnconfigure(1, weight=2)
    result_frame.rowconfigure(0, weight=1)
    
    return result_frame


def create_left_result_frame(parent):
    """创建左侧结果显示框架"""
    left_frame = ttk.LabelFrame(parent, text="页面序列与统计", padding="10")
    left_frame.columnconfigure(0, weight=1)
    left_frame.rowconfigure(1, weight=1)
    
    # 序列显示
    ttk.Label(left_frame, text="页面访问序列:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
    sequence_text = scrolledtext.ScrolledText(left_frame, height=8, width=30)
    sequence_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    left_frame.sequence_text = sequence_text
    
    # 统计信息
    stats_frame = ttk.Frame(left_frame)
    stats_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
    
    stats_label = ttk.Label(stats_frame, text="", font=("Arial", 10))
    stats_label.pack(anchor=tk.W)
    left_frame.stats_label = stats_label
    
    return left_frame


def create_right_result_frame(parent):
    """创建右侧结果显示框架"""
    right_frame = ttk.LabelFrame(parent, text="算法执行过程", padding="10")
    right_frame.columnconfigure(0, weight=1)
    right_frame.rowconfigure(0, weight=1)
    
    process_text = scrolledtext.ScrolledText(right_frame, height=20, width=60)
    process_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    right_frame.process_text = process_text
    
    return right_frame

