N, M = map(int, input().split())
ab, ans = [list(map(int, input().split())) for _ in range(M)], [0 for _ in range(N)]
n = 1
while  True:
    for i in range(M):
        for  j in  range(0, 2):
            if  ab[i][j] == n:
                ans[n - 1] += 1
    if n == N:
        break
    n = n + 1
for  i in  range(N):
    print(ans[i])