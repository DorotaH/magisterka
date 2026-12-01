from math import gcd
from functools import reduce

n, a = int(input()), list(map(int, input().split()))

print((reduce(gcd, a)))
