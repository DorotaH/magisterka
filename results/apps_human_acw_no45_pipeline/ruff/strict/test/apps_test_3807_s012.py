def g(m, s, n):
    k = int(m ** (1 / 3))
    if m == 0 or k == 1:
        return m + s, m + n
    x, y = k**3, (k - 1) ** 3
    a = g(m - x, x + s, 1 + n)
    b = g(x - y - 1, y + s, 1 + n)
    return b if b[1] > a[1] else a


s, n = g(int(input()), 0, 0)
print(n, s)
