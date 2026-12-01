n, d = map(int, input().split())
t = list(map(int, input().split()))
T = sum(t, 0) + (10 * (n - 1))
if not T > d:
    print(2 * (n - 1) + (d - T) // 5)
else:
    print(-1)
