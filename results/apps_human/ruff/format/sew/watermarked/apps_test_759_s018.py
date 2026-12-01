R = lambda: list(map(int, input().split()))

hh, mm = R()
h, d, c, n = R()

import math

cb = math.ceil((1.0 * h) / n) * c

mn, e = hh * 60 + mm, 20 * 60

dp = 0.8 * c

if not (mn <= e):
    cb = cb * 0.8
else:
    nh = h + d * (e - mn)
    cb = min(cb, math.ceil((nh * 1.0) / n) * dp)

print(cb)
