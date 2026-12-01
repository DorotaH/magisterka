n, m = map(int, input().split())
ans1 = 0
a = [input() for _ in range(n)]
ans = list(map(int, input().split()))
for i in range(m):
    d = {}
    ma = -1
    for j in range(n):
        d[a[j][i]] = d.get(a[j][i], 0) + 1
        ma = max(ma, d[a[j][i]])
    ans1 += ans[i] * ma
print(ans1)
