n = int(input())
L = list(map(int, input().split()))

from math import gcd
from functools import reduce


def lcm(x, y):
    return y * x // gcd(x, y)
    

a = reduce(lcm, L)

ans = sum((a - 1) % L[i] for i in range(n))
print(ans)
