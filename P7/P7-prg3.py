def is_prime(x):
    if x < 2:
        return False
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            return False
    return True


def sum_primes(m, n):
    total = 0
    for num in range(m, n + 1):
        if is_prime(num):
            total += num
    return total


if __name__ == "__main__":
    m = int(input("请输入正整数m："))
    n = int(input("请输入正整数n："))
    print(f"{m}到{n}之间的所有素数的和为：{sum_primes(m,n)}")
