m = int(input())


def rec(m):
    if m < 0:
        return (-1, 0)
    if m == 0:
        return (0, 0)
    a = int(pow((m + 1e-9), (1 / 3)))
    u, v = m - a**3, a**3 - (a - 1) ** 3 - 1
    x, y = rec(u)
    q, w = rec(v)
    return max((1 + x, a**3 + y), (1 + q, (a - 1) ** 3 + w))


print(*rec(m))
