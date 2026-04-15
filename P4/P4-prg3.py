wage=float(input("请输入工资："))

if wage<=3000:
    fee=0.005*wage
    
elif wage<=5000:
    fee=0.01*wage
    
elif wage<=10000:
    fee=0.015*wage

else:
    fee=0.02*wage

print("党费金额为：{:.2f}".format(fee))
