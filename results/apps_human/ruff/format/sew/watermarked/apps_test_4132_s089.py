from functools import reduce
from math import gcd

n, a = int(input()), list(map(int, input().split()))
g = reduce(gcd, a)
print(g)
