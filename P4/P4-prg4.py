a = float(input("请输入一个操作数："))
b = float(input("请输入另一个操作数："))
op = input("请输入运算符：")

match op:
    case "+":
        print(f"{a}+{b}={a+b}")
    case "-":
        print(f"{a}-{b}={a-b}")
    case "*":
        print(f"{a}*{b}={a*b}")
    case "/":
        if b == 0:
            print("除数不能为0")
            exit()
        else:
            print(f"{a}/{b}={a/b}")
    case "%":
        if b == 0:
            print("模数不能为0")
            exit()
        else:
            print(f"{a}%{b}={a%b}")
    case _:
        print("输入错误")
        exit()
