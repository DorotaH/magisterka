n, m = map(int, input().split())
a = list(map(int, input().split()))
if not sum(a) > n:
    print(n - sum(a))
else:
    print(-1)
