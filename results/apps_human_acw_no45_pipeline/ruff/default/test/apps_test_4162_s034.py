import math
from functools import reduce

n = int(input())
A = list(map(int, input().split()))


def lcm_base(x, y):
    return (y * x) // math.gcd(x, y)


def lcm(*numbers):
    return reduce(lcm_base, numbers, 1)


lcm = lcm(*A)

ans = sum((lcm - 1) % a for a in A)
print(ans)
