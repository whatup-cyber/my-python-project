"""简单计算器模块：提供加、减、乘、除四个基本运算。"""


def add(a, b):
    """返回 a 与 b 的和。"""
    return a + b


def subtract(a, b):
    """返回 a 与 b 的差。"""
    return a - b


def multiply(a, b):
    """返回 a 与 b 的积。"""
    return a * b


def divide(a, b):
    """返回 a 除以 b 的商，除数为 0 时抛出 ValueError。"""
    if b == 0:
        raise ValueError("除数不能为 0")
    return a / b
