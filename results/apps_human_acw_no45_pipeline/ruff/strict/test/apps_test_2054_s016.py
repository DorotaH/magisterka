for _ in range(int(input())):
    n, m = map(int, input().split())
    if m > n:
        n, m = m, n
    n = min(n, 2 * m)
    print((m + n) // 3)
