import numpy as np

n, s, *a = map(int, open(0).read().split())
mod = 998244353
d = np.zeros(1 + s, dtype=np.int64)
d[0] = 1
for x in a:
    p = 2 * d
    if x <= s:
        p[x:] += d[: s - x + 1]
    p %= mod
    d = p
print(d[-1])
