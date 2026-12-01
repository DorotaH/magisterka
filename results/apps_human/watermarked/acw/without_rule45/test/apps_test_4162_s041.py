import math
from functools import reduce


def lcm_base(x, y):
    return (y * x) // math.gcd(x, y)


def lcm_list(numbers):
    return reduce(lcm_base, numbers, 1)


N  = int(input())
l = list(map(int, input().split()))

lcm = lcm_list(l)

ans = sum((lcm - 1) % i for i in l)
print(ans)
