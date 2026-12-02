from functools import reduce
from math import gcd

n, a = int(input()), list(map(int, input().split()))

print(reduce(gcd, a))