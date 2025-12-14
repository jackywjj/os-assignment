"""
最佳置换（OPT）页面置换算法实现
"""

from .base import PageReplacementAlgorithm


class OPTAlgorithm(PageReplacementAlgorithm):
    """最佳置换（OPT）页面置换算法"""
    
    def __init__(self, frame_count, page_sequence):
        """
        初始化OPT算法
        :param frame_count: 内存帧数
        :param page_sequence: 完整的页面访问序列（OPT需要预知未来）
        """
        super().__init__(frame_count)
        self.page_sequence = page_sequence
        self.current_index = 0
    
    def reset(self):
        super().reset()
        self.current_index = 0
    
    def access_page(self, page):
        """
        OPT算法：替换未来最长时间不会被访问的页面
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
            else:
                # 内存已满，找到未来最长时间不会被访问的页面
                opt_page = None
                max_future_distance = -1
                
                # 检查内存中每个页面在未来序列中的位置
                for mem_page in self.memory:
                    # 查找该页面在未来序列中第一次出现的位置
                    future_distance = float('inf')
                    for i in range(self.current_index + 1, len(self.page_sequence)):
                        if self.page_sequence[i] == mem_page:
                            future_distance = i - self.current_index
                            break
                    
                    # 如果该页面未来不会再被访问，优先替换它
                    if future_distance == float('inf'):
                        opt_page = mem_page
                        break
                    # 否则，选择未来最长时间不会被访问的页面
                    elif future_distance > max_future_distance:
                        max_future_distance = future_distance
                        opt_page = mem_page
                
                # 替换OPT页面
                replaced_page = opt_page
                self.memory.remove(replaced_page)
                self.memory.append(page)
        
        self.current_index += 1
        
        # 记录访问历史
        self.access_history.append({
            'page': page,
            'is_hit': is_hit,
            'memory': self.memory.copy(),
            'replaced_page': replaced_page
        })
        
        return is_hit, self.memory.copy(), replaced_page

