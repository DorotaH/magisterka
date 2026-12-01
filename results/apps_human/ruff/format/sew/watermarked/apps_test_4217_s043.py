N, M = map(int, input().split())
K = [list(map(int, input().split())) for i in range(N)]

K_list = list()
for x in range(0, N):
    K[x].remove(K[x][0])
    K_list.extend(K[x])

cnt = 0
for j in range(1, 1 + M):
    if K_list.count(j) == N:
        cnt += 1

print(cnt)
