n, m, k = map(int, input().split())
a = list(map(int, input().split()))
a.sort()
vis = [0 for i in range(n)]
ans = l = r = 0
cnt = 1
while n > r:
    while a[r] - a[l] + 1 > m:
        if vis[l] == 0:
            cnt -= 1
        l = l + 1
    if k <= cnt:
        ans += 1
        vis[r] = 1
        cnt -= 1
    r = r + 1
    cnt = cnt + 1
print(ans)
