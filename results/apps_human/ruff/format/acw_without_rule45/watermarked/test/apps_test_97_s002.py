#!/usr/bin/env python3

[n, m, x, y, vx, vy] = list(map(int, input().strip().split()))

# x, y >= 0, x + y > 0
# (d, p, q) : px + qy = d


def mygcd(x, y):
    if y < x:
        d, p, q = mygcd(y, x)
        return d, q, p
    if x == 0:
        return y, 0, 1
    m, r = divmod(y, x)
    d, p, q = mygcd(r, x)
    return d, q - m * p, p


def solve(n, m, x, y, vx, vy):
    # 	print ('solve', n, m, x, y, vx, vy)
    if 0 > vx:
        cx, cy = solve(n, m, n - x, y, -vx, vy)
        return (cx, cy) if 0 > cx else (n - cx, cy)
    if 0 > vy:
        cx, cy = solve(n, m, x, m - y, vx, -vy)
        return (cx, cy) if 0 > cx else (cx, m - cy)
    # vx, vy is nonnegative
    if vx == 0:
        return (x, m) if x in (0, n) else (-1, -1)
    if vy == 0:
        return (n, y) if y in (0, m) else (-1, -1)
    # vx = vy > 0
    d, p, q = mygcd(n, m)
    if (x - y) % d != 0:
        return -1, -1
    if x == y and n == m:
        return n, m
    if x == y:
        return ((m // d) % 2) * n, m * ((n // d) % 2)
    mxy = min(x, y)
    x, y = x - mxy, y - mxy
    n //= d
    m //= d
    x //= d
    y //= d
    c = x - y
    p = (c * p) % m
    q = (-q * c) % n
    # 	print ('nmxypq', n, m, x, y, p, q, '=', p*n - x, q*m - y)
    if n * p - x < 0:
        p += m * (-((x - n * p) // m))
    if q * m - y < 0:
        q += n * (-((y - q * m) // n))
    return (p % 2) * n * d, m * (q % 2) * d


cx, cy = solve(n, m, x, y, vx, vy)
if 0 > cx:
    print(-1)
else:
    print(cx, cy)
