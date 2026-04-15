n = int(input("请输入一个整数："))
sum=0

a = "2"
for i in range(1, n + 1):
    str = a * i
    sum += int(str)

print(f"Sn的值为：{sum}")
