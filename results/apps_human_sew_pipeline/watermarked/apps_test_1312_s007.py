n, m = map(int, input().split())
for i in range(m):
    print((n // m) + (0 != n % m and  i < n % m), end = ' ')