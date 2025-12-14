"""
最近最久未使用（LRU）页面置换算法实现
"""

from .base import PageReplacementAlgorithm


class LRUAlgorithm(PageReplacementAlgorithm):
    """最近最久未使用（LRU）页面置换算法"""
    
    def __init__(self, frame_count):
        super().__init__(frame_count)
        self.access_time = {}  # 记录每个页面的最后访问时间
        self.time_counter = 0  # 时间计数器
    
    def reset(self):
        super().reset()
        self.access_time = {}
        self.time_counter = 0
    
    def access_page(self, page):
        """
        LRU算法：替换最近最久未使用的页面
        """
        self.time_counter += 1
        replaced_page = None
        
        # 页面已在内存中（命中）
        if page in self.memory:
            self.page_hits += 1
            is_hit = True
            # 更新访问时间
            self.access_time[page] = self.time_counter
        else:
            # 页面不在内存中（缺页）
            self.page_faults += 1
            is_hit = False
            
            if len(self.memory) < self.frame_count:
                # 内存未满，直接添加
                self.memory.append(page)
                self.access_time[page] = self.time_counter
            else:
                # 内存已满，找到最近最久未使用的页面
                lru_page = None
                lru_time = float('inf')
                
                for mem_page in self.memory:
                    if self.access_time[mem_page] < lru_time:
                        lru_time = self.access_time[mem_page]
                        lru_page = mem_page
                
                # 替换LRU页面
                replaced_page = lru_page
                self.memory.remove(replaced_page)
                del self.access_time[replaced_page]
                self.memory.append(page)
                self.access_time[page] = self.time_counter
        
        # 记录访问历史
        self.access_history.append({
            'page': page,
            'is_hit': is_hit,
            'memory': self.memory.copy(),
            'replaced_page': replaced_page
        })
        
        return is_hit, self.memory.copy(), replaced_page

