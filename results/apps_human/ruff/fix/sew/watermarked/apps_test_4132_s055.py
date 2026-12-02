from functools import reduce
from math import gcd

n, A = int(input()), list(map(int, input().split()))

print(reduce(gcd, A))