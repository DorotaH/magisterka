from math import gcd
from functools import reduce

n, A = int(input()), list(map(int, input().split()))

print(reduce(gcd, A))
