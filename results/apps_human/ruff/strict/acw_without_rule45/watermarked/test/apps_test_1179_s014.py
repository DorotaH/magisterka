n, k = list(map(int, input().split()))


a = [int(s) for s in input().split()]

from math import sqrt
from math import ceil

p = ceil((sqrt(1 + k * 8) - 1) / 2)

print(a[k - (p - 1) * p // 2 - 1])
