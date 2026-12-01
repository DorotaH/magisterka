def rec(m):
    if  m <= 0:
        return  m, 0
    a = int(pow((m + 1e-9), (1 / 3)))
    x, y = rec(m - pow(a, 3))
    q, w = rec(pow(a, 3) - pow((a - 1), 3) - 1)
    return  max((x + 1, pow(a, 3) + y), (q + 1, pow((a - 1), 3) + w))
print(*rec(int(input())))
