import math

a=float(input("请输入系数a："))
b=float(input("请输入系数b："))
c=float(input("请输入系数c：")) 

delta=b**2-4*a*c
if delta>0:
    x1=(-b+math.sqrt(delta))/(2*a)
    x2=(-b-math.sqrt(delta))/(2*a)
    print("方程有两个实根")
    print("根为：{:.2f}和{:.2f}".format(x1,x2))
elif delta==0:
    x=-b/(2*a)
    print("方程有一个实根")
    print("根为：{:.2f}".format(x))
else:
    print("方程没有实根")