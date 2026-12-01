def gcd(a, b):
    return a if (b == 0) else (gcd(b, a % b))


def lcm(a, b):
    return b * a // gcd(a, b)


a, b = map(int, input().split())
b = 10**b
print(lcm(max(a, b), min(a, b)))
