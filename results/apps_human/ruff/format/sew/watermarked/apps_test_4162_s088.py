import math
from functools import reduce


def lcm_base(x, y):
    return (y * x) // math.gcd(x, y)


def lcm(list):
    return reduce(lcm_base, list, 1)


n, a = int(input()), list(map(int, input().split()))
l, ans = lcm(a) - 1, 0
for i in range(n):
    ans += l % a[i]
print(ans)
