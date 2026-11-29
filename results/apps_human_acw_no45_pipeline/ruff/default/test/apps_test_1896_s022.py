def s(n):
    a1 = 0
    n += 1
    d = 6
    an = a1 + (n - 1) * d
    return (a1 + an) // 2 * n


print(1 + s(int(input())))
