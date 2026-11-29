N, M = list(map(int, input().split()))
ka = [[int(x) for x in input().split()] for _ in range(N)]
K = list()
A = list()
for i in range(N):
    K.append(ka[i][0])
    A.append(ka[i][1:])
ans = [0] * (1 + M)
for i in range(N):
    for j in range(K[i]):
        ans[A[i][j]] += 1
cnt = sum(bool(ans[i] == N) for i in range(1 + M))
print(cnt)
