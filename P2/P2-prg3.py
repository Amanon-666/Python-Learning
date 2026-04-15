import math

r = float(input("请输入半径："))
pi = math.pi
area = 4 * pi * r**2
volume = (4 * pi * r**3) / 3
print(str.format("球的表面积为：{0:2.2f}，体积为：{1:2.2f}", area, volume))
