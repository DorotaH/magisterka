#dt = {} for i in x: dt[i] = dt.get(i,0)+1
#dt = {k:v for k,v in sorted(x.items(), key=lambda i: i[1])}
ipnl = lambda n: [int(input()) for _ in range(n)]
inp = lambda : int(input())
ip = lambda : [int(w) for w in input().split()]

n, m, k = ip()
laz = [ip() for _ in range(k)]
dp = [[1 for _ in range(1 + m)] for _ in range(1 + n)]
for j in laz:
    x, y, t, f = j
    dp[x][y] = 0
    for i in range(1, 1 + n):
        reach = i + y - t - abs(x - i)
        if reach > 0 and reach % f == 0:
            dp[i][y] = 0
    for i in range(1, 1 + m):
        reach = i + x - t - abs(y - i)
        if reach > 0 and reach % f == 0:
            dp[x][i] = 0
for i in range(1, 1 + n):
    for j in range(1, 1 + m):
        cur, left, up = dp[i][j], dp[i][j - 1], dp[i - 1][j]
        dp[i][j] = cur * left or cur * up

if dp[-1][-1]:
    print("YES")
    print(m + n - 2)
else:
    print("NO")



