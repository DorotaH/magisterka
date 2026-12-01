N , M = map(int, input().split())
K = [list(map(int, input().split())) for _ in range(N)]
K_list = []
for x in range(N):
    K[x].remove(K[x][0])
    K_list.extend(K[x])

cnt = sum(bool(K_list.count(j) == N)
      for j in range(1, 1 + M))
print(cnt)
