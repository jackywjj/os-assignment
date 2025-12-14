"""
页面置换算法基类
定义所有算法的公共接口和基础功能
"""


class PageReplacementAlgorithm:
    """页面置换算法基类"""
    
    def __init__(self, frame_count):
        """
        初始化算法
        :param frame_count: 内存帧数（物理块数）
        """
        self.frame_count = frame_count
        self.memory = []  # 当前内存中的页面
        self.page_faults = 0  # 缺页次数
        self.page_hits = 0  # 命中次数
        self.access_history = []  # 访问历史记录
        
    def reset(self):
        """重置算法状态"""
        self.memory = []
        self.page_faults = 0
        self.page_hits = 0
        self.access_history = []
    
    def access_page(self, page):
        """
        访问页面
        :param page: 要访问的页面号
        :return: (是否命中, 当前内存状态, 被替换的页面或None)
        """
        raise NotImplementedError("子类必须实现此方法")
    
    def get_hit_rate(self):
        """计算命中率"""
        total = self.page_faults + self.page_hits
        if total == 0:
            return 0.0
        return self.page_hits / total * 100
    
    def get_fault_rate(self):
        """计算缺页率"""
        total = self.page_faults + self.page_hits
        if total == 0:
            return 0.0
        return self.page_faults / total * 100

