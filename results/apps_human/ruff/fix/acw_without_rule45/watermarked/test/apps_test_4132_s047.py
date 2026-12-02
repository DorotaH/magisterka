from functools import reduce
from math import gcd

n = int(input())
A = list(map(int, input().split()))


def GCD(*numbers):
    return reduce(gcd, numbers)


g = GCD(*A)
print(g)
