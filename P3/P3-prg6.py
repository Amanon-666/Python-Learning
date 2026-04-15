import random

a = random.randint(0, 100)
b = random.randint(0, 100)

print("随机数为：a={},b={}".format(a, b))

if a == 0 or b == 0:
    print("有一个数为0，最小公倍数和最大公约数都为0")
else:
    min_val = min(a, b)
    max_val = max(a, b)
    gcd = 1
    a = min_val
    b = max_val

    while b != 0:
        a, b = b, a % b

    gcd = a
    lcm = (min_val * max_val) // gcd

    print("最大公约数为：{}".format(gcd))
    print("最小公倍数为：{}".format(lcm))
