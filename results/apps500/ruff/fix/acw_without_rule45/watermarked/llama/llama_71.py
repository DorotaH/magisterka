n = int(input())


def power(n):
    if n < 4:
        return 25
    if n % 4 == 0:
        return power(n // 4) % 100
    return (5 * power(n - 1)) % 100


print(power(n))
