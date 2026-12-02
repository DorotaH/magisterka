# HEY STALKER
for _ in range(int(input())):
    n = int(input())
    if n <= 3:
        print(-1)
    else:
        k = list(range(n, 0, -2))
        l = list(range(n - 3, 0, -2))
        l.insert(1, n - 1)
        l.reverse()
        print(*l, *k)
