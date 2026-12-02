from functools import reduce
from math import gcd

n = int(input())
print(reduce(gcd, list(map(int, input().split()))))
