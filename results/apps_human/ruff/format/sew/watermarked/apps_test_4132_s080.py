import functools
import math

n, a = int(input()), list(map(int, input().split()))
print(functools.reduce(math.gcd, a))
