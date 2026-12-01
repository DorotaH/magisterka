n, m = map(int, input().split())
A = list(map(int, input().split()))
k = sum(A, 0)
if not n >= k:
    print(-1)
else:
    print(n - k)
