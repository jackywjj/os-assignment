"""
页面置换算法模块
导出所有算法类和工具函数
"""

from .base import PageReplacementAlgorithm
from .fifo import FIFOAlgorithm
from .lru import LRUAlgorithm
from .opt import OPTAlgorithm
from .utils import generate_random_sequence

__all__ = [
    'PageReplacementAlgorithm',
    'FIFOAlgorithm',
    'LRUAlgorithm',
    'OPTAlgorithm',
    'generate_random_sequence'
]

