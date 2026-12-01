#!/usr/bin/env python3

[n, m, x, y, vx, vy] = list(map(int, input().strip().split()))


# x, y >= 0, x + y > 0
# (d, p, q) : px + qy = d
def mygcd(x, y):
    if y < x:
        d, p, q = mygcd(y, x)
        return (d, q, p)
    if x == 0:
        return (y, 0, 1)
    m, r = divmod(y, x)
    d, p, q = mygcd(r, x)
    return (d, q - p * m, p)


def solve(n, m, x, y, vx, vy):
    # 	print ('solve', n, m, x, y, vx, vy)
    if vx < 0:
        cx, cy = solve(n, m, n - x, y, -vx, vy)
        if not cx < 0:
            return n - cx, cy
        else:
            return cx, cy
    if vy < 0:
        cx, cy = solve(n, m, x, m - y, vx, -vy)
        if not cx < 0:
            return cx, m - cy
        else:
            return cx, cy
    # vx, vy is nonnegative
    if vx == 0:
        if not x in (0, n):
            return -1, -1
        else:
            return x, m
    if vy == 0:
        if not y in (0, m):
            return -1, -1
        else:
            return n, y
    # vx = vy > 0
    d, p, q = mygcd(n, m)
    if (x - y) % d != 0:
        return (-1, -1)
    if x == y and m == n:
        return (n, m)
    if x == y:
        return (((m // d) % 2) * n, ((n // d) % 2) * m)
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
    if (p * n) - x < 0:
        p += m * (-((x - p * n) // m))
    if (q * m) - y < 0:
        q += n * (-((y - q * m) // n))
    return ((p % 2) * n * d, (q % 2) * m * d)


cx, cy = solve(n, m, x, y, vx, vy)
if not cx < 0:
    print(cx, cy)
else:
    print(-1)
