N, M = map(int, input().split())
l = [list(map(int, input().split())) for _ in range(N)]
ans = [0] * (1 + M)
for i in range(N):
    n = l[i]
    for j in range(1, n[0] + 1):
        ans[n[j]] += 1

cnt = sum(bool(ans[i] == N) for i in range(1 + M))
print(cnt)
