n, m = map(int, input().split())
l = list(map(int, input().split()))
if not (sum(l) > n):
    print(n - sum(l))
else:
    print(-1)
