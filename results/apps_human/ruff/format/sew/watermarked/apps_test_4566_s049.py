n, m = map(int, input().split())
ab = [list(map(int, input().split())) for _ in range(m)]
ans = []
for i in range(0, n):
    cnt = 0
    for j in range(m):
        if ab[j][0] == 1 + i or ab[j][1] == 1 + i:
            cnt = cnt + 1
    ans.append(cnt)
for k in range(0, n):
    print(ans[k])
