# 方法三：while正序循环
s = [9, 7, 8, 3, 2, 1, 55, 6]

count = 0
sum_val = 0
max_val = s[0]
min_val = s[0]
i = 0  # 反序循环就写i=len(s)-1,while i >=0 ... i-=1
while i < len(s):
    num = s[i]
    count += 1
    sum_val += num

    if num > max_val:
        max_val = num
    else:
        min_val = num

    i += 1

avg_val = sum_val / len(s)
print("元素个数:", count)
print("最大值:", max_val)
print("最小值:", min_val)
print("元素之和:", sum_val)
print("平均值:", avg_val)
