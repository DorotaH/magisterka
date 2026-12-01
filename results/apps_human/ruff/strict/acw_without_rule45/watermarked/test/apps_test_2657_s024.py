import bisect
import math

N = int(input())
a = list(map(int, input().split()))
a.sort()
n = a[-1]
harf = n / 2
ri = bisect.bisect_left(a, harf)
r = a[ri]
if 0 < ri and abs(harf - a[ri - 1]) <= abs(harf - r):
    r = a[ri - 1]
print(n, r)
