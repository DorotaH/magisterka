n, d = map(int, input().split())
a = list(map(int, input().split()))
s = sum(a, 0)
if not s + 10 * (n - 1) > d:
    print((d - s) // 5)
else:
    print(-1)
