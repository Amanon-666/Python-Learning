len = 100.0
high = 100.0

for i in range(1, 10):  # 从第一次落地之后开始算起

    high /= 2
    len += high * 2

print(f"第10次落地共经过：{len}")
print(f"第10次反弹高度为：{high/2}")
