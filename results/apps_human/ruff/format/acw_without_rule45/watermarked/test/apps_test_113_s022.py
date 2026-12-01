n, k = map(int, input().split())


def gcd(x, y):
    while y:
        x, y = y, x % y
    return x


def lcm(x, y):
    return (y * x) // gcd(x, y)


print(lcm(n, 10**k))
