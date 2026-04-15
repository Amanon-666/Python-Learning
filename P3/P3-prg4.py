import math

a=float(input("请输入边长a："))
b=float(input("请输入边长b："))
c=float(input("请输入边长c："))

if a+c>b and a+b>c and b+c>a:    
    print("可以构成三角形")
    
    l=a+b+c
    p=l/2
    area=math.sqrt(p*(p-a)*(p-b)*(p-c))

    print("周长为：{:.2f}".format(l))
    print("面积为：{:.2f}".format(area))

else:
    print("不能构成三角形")


