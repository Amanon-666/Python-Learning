import math

a = 1
b = -10
c = 16

delta = b**2 - 4 * a * c

x1 = (-b + math.sqrt(delta)) / (2 * a)
x2 = (-b - math.sqrt(delta)) / (2 * a)

print("方程 x² -10x +16 = 0 的解为：")
print(f"x1 = {x1:.0f}")
print(f"x2 = {x2:.0f}")
