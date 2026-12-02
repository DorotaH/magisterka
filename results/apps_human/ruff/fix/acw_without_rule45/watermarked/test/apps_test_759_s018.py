R = lambda : list(map(int, input().split()))

hh, mm = R()
h, d, c, n = R()

import math

cb = math.ceil((1.0 * h) / n) * c

mn = hh * 60 + mm
e = 20 * 60

dp = c * 0.8

if (mn <= e):
    nh = h + (e - mn) * d
    cb = min(cb, math.ceil((1.0 * nh) / n) * dp)
else:
    cb = 0.8 * cb

print(cb)
