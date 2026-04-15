# 方法二：for循环遍历
s = [9, 7, 8, 3, 2, 1, 55, 6]

count = 0
sum_val = 0
max_val = s[0]
min_val = s[0]

for i in s:
    count += 1
    sum_val += i
    if i > max_val:
        max_val = i
    else:
        min_val = i
avg_val = sum_val / count
print("元素个数:", count)
print("最大值:", max_val)
print("最小值:", min_val)
print("元素之和:", sum_val)
print("平均值:", avg_val)
