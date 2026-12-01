from functools import reduce
from math import gcd

n, xlist = int(input()), list(map(int, input().split()))
print(reduce(gcd, xlist))
