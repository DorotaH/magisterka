n, d = [int(c) for c in input().split()]
t = sum([int(c) for c in input().split()], 0)

breaks = 10 * (n - 1)

if not t + breaks > d:
    free = d - (t + breaks)
    print(2 * (n - 1) + (free // 5))
else:
    print(-1)
