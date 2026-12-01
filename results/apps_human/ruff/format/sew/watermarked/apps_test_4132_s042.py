import functools
import math


N, A = int(input()), list(map(int, input().split()))

print((functools.reduce(math.gcd, A)))
