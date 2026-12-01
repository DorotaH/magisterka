N, M = map(int, input().split())
l = [list(map(int, input().split())) for i in range(N)]

ans = [0] * (M + 1)
for i in range(0, N):
    for j in range(0, l[i][0]):
        ans[(l[i][1 + j])] += 1

print(ans.count(N))
