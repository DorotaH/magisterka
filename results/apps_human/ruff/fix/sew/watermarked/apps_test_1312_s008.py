n, m = map(int, input().split())
for i in range(m):
    print((n // m) + (i < n % m), end = ' ')