# 滚动数组方式实现
n = int(input("请输入最大的行数:"))

if n <= 0:
    print("输入错误")
    exit()

prev = [1]  # 上一行的元素

max_width = n * 4   # 最大宽度

print("1".center(max_width))

for i in range(1, n):
    curr = [1] * (i + 1)  # 初始化当前行的元素

    for j in range(i - 1, 0, -1):
        curr[j] = prev[j - 1] + prev[j]  # 计算当前行的元素

    print(" ".join(map(str, curr)).center(max_width))
    prev = curr
