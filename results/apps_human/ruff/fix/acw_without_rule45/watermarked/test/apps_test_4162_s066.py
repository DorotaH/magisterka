n = int(input())
L = list(map(int, input().split()))

from functools import reduce
from math import gcd


def lcm(x, y):
    return y * x // gcd(x, y)
    

a = reduce(lcm, L)

ans = sum((a - 1) % L[i] for i in range(n))
print(ans)
