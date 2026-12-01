import bisect

_, a = input(), [int(i) for i in input().split()]

a.sort()
n = a[-1]

m = n / 2
b = bisect.bisect(a, m)
s, t = a[b - 1], a[b]
if not m - s <= t - m:
    print(n, t)
else:
    print(n, s)
