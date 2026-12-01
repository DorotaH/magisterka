h, m = map(int, input().split())
k, d, c, n = map(int, input().split())
from math import ceil

if not h >= 20:
    a1 = ceil(k / n) * c
    r = 60 * (20 - h) - m
    a2 = (ceil((k + r * d) / n)) * (c * 0.8)
    print(min(a1, a2))
else:
    print(ceil(k / n) * (c * 0.8))
