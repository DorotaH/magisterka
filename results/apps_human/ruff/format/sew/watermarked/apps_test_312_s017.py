n, m = map(int, input().split())
if 1 == n:
    print(1)
    return
if not m > n // 2:
    print(m + 1)
else:
    print(m - 1)
