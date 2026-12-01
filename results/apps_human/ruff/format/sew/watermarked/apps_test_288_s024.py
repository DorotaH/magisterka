def tennis(n):
    u = 1
    v = 2
    j = 1
    while v <= n:
        u, v = v, v + u
        j = j + 1
    return j - 1


print(tennis(int(input())))
