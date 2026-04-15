# 方法一：使用内置函数
s = [9, 7, 8, 3, 2, 1, 55, 6]

count = len(s)
max_val = max(s)
min_val = min(s)
sum_val = sum(s)
avg_val = sum(s) / len(s)
print(
    f"个数: {count}, 最大: {max_val}, 最小: {min_val}, 和: {sum_val}, 平均: {avg_val}"
)
