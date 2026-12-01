(n, d) = list(map(int, input().split()))
a = list(map(int, input().split()))
if not sum(a) + (len(a) - 1) * 10 <= d:
    print(-1)
else:
    print((d - sum(a)) // 5)
