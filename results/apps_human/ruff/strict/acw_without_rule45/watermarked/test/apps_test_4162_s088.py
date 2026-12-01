import math
from functools import reduce


def lcm_base(x, y):
    return (y * x) // math.gcd(x, y)


def lcm(list):
    return reduce(lcm_base, list, 1)


n = int(input())
a = list(map(int, input().split()))
l = lcm(a) - 1
ans = sum(l % a[i] for i in range(n))
print(ans)
