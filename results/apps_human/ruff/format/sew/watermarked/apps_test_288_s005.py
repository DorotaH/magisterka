def solve(n):
    k = 0
    f1 = 1
    f2 = 2
    while not f1 <= n < f2:
        k = k + 1
        t = f1
        f1 = f2
        f2 = t + f1
    return k


n = int(input())
print(solve(n))
