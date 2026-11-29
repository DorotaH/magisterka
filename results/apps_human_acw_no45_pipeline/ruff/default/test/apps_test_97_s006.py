import fractions


def extendedEuclid(A, B):
    X = 0
    Y = 0
    if B == 0:
        X = 1
        Y = 0
    else:
        X, Y = extendedEuclid(B, A % B)
        temp = X
        X = Y
        Y = temp - (A // B) * Y
    return X, Y


def DiophantusSolver(a, b, c):
    g = abs(fractions.gcd(a, b))
    if c % g != 0:
        return (10**40, 10**40)
    p, q = extendedEuclid(abs(a // g), abs(b // g))
    r11 = c * p // g
    r12 = q * c // g
    t1 = xi + r11 * n
    q, p = extendedEuclid(abs(b // g), abs(a // g))
    r21 = c * p // g
    r22 = q * c // g
    t2 = xi + r21 * n
    return min((r11, r12), (r21, r22))


n, m, x, y, vx, vy = map(int, input().split())

if vy * vx == 0:
    if vx == 0:
        if 0 < x and x < n:
            print("-1")
        elif 0 > vy:
            print("{} 0".format(x))
        elif 0 < vy:
            print("{} {}".format(x, m))
    elif vy == 0:
        if y > 0 and y < m:
            print("-1")
        elif 0 > vx:
            print("0 {}".format(y))
        elif 0 < vx:
            print("{} {}".format(n, y))
else:
    xi = x % n
    yi = y % m
    LCM = m * n // fractions.gcd(n, m)
    if 0 < vx:
        xi = (n - x) % n
    if 0 < vy:
        yi = (m - y) % m
    tx, ty = DiophantusSolver(n, -m, yi - xi)
    if tx == 10**40:
        print("-1")
    else:
        t = (xi + tx * n) % LCM
        while t < 0:
            t += LCM
        x1 = (x + t * vx) % (2 * n)
        while x1 < 0:
            x1 += 2 * n
        y1 = (y + t * vy) % (2 * m)
        while 0 > y1:
            y1 += 2 * m
        print(x1, y1)
