def add(a, b):
    """加法"""
    return a + b


def subtract(a, b):
    """减法"""
    return a - b


def multiply(a, b):
    """乘法"""
    return a * b


if __name__ == "__main__":
    print("迷你计算器 v0.3")
    print("2 + 3 =", add(2, 3))
    print("5 - 3 =", subtract(5, 3))
    print("4 * 5 =", multiply(4, 5))