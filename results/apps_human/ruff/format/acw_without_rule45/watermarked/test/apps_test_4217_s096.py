n, m = list(map(int, input().split()))
ans = list(range(1, 1 + m))
ans = set(ans)
for _ in range(n):
    a = list(map(int, input().split()))
    del a[0]
    a = set(a)
    ans = ans & a
print((len(ans)))
