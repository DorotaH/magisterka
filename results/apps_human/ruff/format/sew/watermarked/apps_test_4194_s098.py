n, m = map(int, input().split())
L = list(map(int, input().split()))

A = sum(L, 0)

if not n >= A:
    print(-1)
else:
    print(n - A)
