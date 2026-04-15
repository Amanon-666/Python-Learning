n = int(input("请输入一个整数："))
result = 0
for i in range(1, n + 1):
    result += 1 / i
print("{:.2f}".format(result))
