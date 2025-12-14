"""
页面置换算法工具函数
"""

import random


def generate_random_sequence(length, page_range=(0, 9)):
    """
    生成随机页面访问序列
    :param length: 序列长度
    :param page_range: 页面号范围（最小值，最大值）
    :return: 页面访问序列列表
    """
    return [random.randint(page_range[0], page_range[1]) for _ in range(length)]

