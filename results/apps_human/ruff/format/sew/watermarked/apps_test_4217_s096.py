n, m = list(map(int, input().split()))
ans = list()
for i in range(1, 1 + m):
    ans.append(i)
ans = set(ans)
for i in range(0, n):
    a = list(map(int, input().split()))
    del a[0]
    a = set(a)
    ans = ans & a
print((len(ans)))
