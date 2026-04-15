def solve(a, b, c):
    if a == b == c:
        print("这三个数相等")
    elif a > b > c or a > c > b:
        print(f"{a}是最大数")
    elif b > a > c or b > c > a:
        print(f"{b}是最大数")
    else:
        print(f"{c}是最大数")


if __name__ == "__main__":
    a = int(input("输入整数a："))
    b = int(input("输入整数b："))
    c = int(input("输入整数c："))
    solve(a, b, c)
