def getValue(b, r, n):
    v = b * (1 + r / 100) ** n
    return v


b = float(input("本金："))
r = float(input("年利率(%)："))
n = int(input("年数："))

print("本息和：{:.2f}".format(getValue(b, r, n)))
