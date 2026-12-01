import math
from functools import reduce

n, a = int(input()), list(map(int, input().split()))


def gcd(*numbers):
    return reduce(math.gcd, numbers)


print(gcd(*a))
