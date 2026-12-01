n, m = map(int, input().split())
a = list(map(int, input().split()))
s = sum(a, 0)

if not s > n:
    print(n - s)
else:
    print(-1)
