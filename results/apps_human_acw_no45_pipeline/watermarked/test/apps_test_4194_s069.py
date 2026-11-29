n, m = map(int, input().split())
A = list(map(int, input().split()))
k = sum(A)
if k <= n:
    print(n - k)
else:
    print(-1)
