n, m = map(int, input().split())
if n == 1:
    print(1)
    return
if n // 2 < m:
    print(m - 1)
else:
    print(1 + m)
