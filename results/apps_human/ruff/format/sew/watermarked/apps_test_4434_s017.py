t = int(input())
for _ in range(0, t):
    n, s = int(input()), 0
    for i in range(0, n // 2):
        s = s + (8 * (i + 1) * (i + 1))
    print(s)
