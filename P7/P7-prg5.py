def ackermann(m, n):
    """
    阿克曼函数 - 一个经典的递归函数
    参数:
        m: 第一个整数（通常较小）
        n: 第二个整数
    返回:
        int: 阿克曼函数计算结果
    """
    if m == 0:
        return n + 1  # 基本情况：当m=0时
    elif n == 0:
        return ackermann(m - 1, 1)  # 当n=0时的递归情况
    else:
        # 双重递归：这是阿克曼函数的核心特性
        return ackermann(m - 1, ackermann(m, n - 1))


def main():
    """主函数：处理用户输入和调用阿克曼函数"""
    try:
        # 获取用户输入
        input_str = input("请输入两个整数m和n(m不大于4，n不大于3)，用空格分隔：")
        m, n = map(int, input_str.split())
        
        # 输入验证
        if m < 0 or n < 0:
            print("错误：m和n必须是非负整数")
            return
        
        if m > 4 or n > 3:
            print("警告：输入值较大，计算可能需要较长时间或导致栈溢出")
            confirm = input("是否继续？(y/n): ")
            if confirm.lower() != 'y':
                print("计算已取消")
                return
        
        # 计算并显示结果
        result = ackermann(m, n)
        print(f"阿克曼函数A({m}, {n}) = {result}")
        
        # 性能提示
        if m >= 3 and n >= 2:
            print("提示：较大的参数会导致指数级增长的递归调用")
            
    except ValueError:
        print("错误：请输入有效的整数")
    except RecursionError:
        print("错误：递归深度过大，请尝试较小的参数")
    except KeyboardInterrupt:
        print("\n程序被用户中断")


if __name__ == "__main__":
    main()