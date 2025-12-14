"""
先进先出（FIFO）页面置换算法实现
"""

from .base import PageReplacementAlgorithm


class FIFOAlgorithm(PageReplacementAlgorithm):
    """先进先出（FIFO）页面置换算法"""
    
    def __init__(self, frame_count):
        super().__init__(frame_count)
        self.queue = []  # 使用队列记录页面进入顺序
    
    def reset(self):
        super().reset()
        self.queue = []
    
    def access_page(self, page):
        """
        FIFO算法：总是替换最早进入内存的页面
        """
        replaced_page = None
        
        # 页面已在内存中（命中）
        if page in self.memory:
            self.page_hits += 1
            is_hit = True
        else:
            # 页面不在内存中（缺页）
            self.page_faults += 1
            is_hit = False
            
            if len(self.memory) < self.frame_count:
                # 内存未满，直接添加
                self.memory.append(page)
                self.queue.append(page)
            else:
                # 内存已满，替换最早进入的页面
                replaced_page = self.queue[0]
                self.memory.remove(replaced_page)
                self.queue.remove(replaced_page)
                self.memory.append(page)
                self.queue.append(page)
        
        # 记录访问历史
        self.access_history.append({
            'page': page,
            'is_hit': is_hit,
            'memory': self.memory.copy(),
            'replaced_page': replaced_page
        })
        
        return is_hit, self.memory.copy(), replaced_page

