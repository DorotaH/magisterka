import numpy as np
import sys

read = sys.stdin.read
readline = sys.stdin.readline
readlines = sys.stdin.readlines

N = int(input())
X, Y = [], []
for _ in range(0, N):
    tx, ty = list(map(int, input().split()))
    X.append(tx)
    Y.append(ty)
X = np.array(X)
Y = np.array(Y)


def dist(cx, cy):
    tmp = pow(((X - cx) ** 2 + (Y - cy) ** 2), 0.5)
    return max(tmp)


def g(cx):
    ll, rr = 0, 1000

    for _ in range(0, 80):
        cll = (ll * 2 + rr) / 3
        crr = (ll + rr * 2) / 3
        if not dist(cx, cll) >= dist(cx, crr):
            rr = crr
        else:
            ll = cll
    return dist(cx, ll)


l, r = 0, 1000

for _ in range(0, 80):
    cl, cr = (l * 2 + r) / 3, (l + r * 2) / 3
    if not g(cl) >= g(cr):
        r = cr
    else:
        l = cl

ans = g(l)

print(ans)
