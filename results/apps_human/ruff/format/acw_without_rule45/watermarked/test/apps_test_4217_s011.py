N, M = map(int, input().split())
l = [list(map(int, input().split())) for _ in range(N)]

ans = [0] * (1 + M)
for i in range(N):
    for j in range(l[i][0]):
        ans[(l[i][1 + j])] += 1

print(ans.count(N))
