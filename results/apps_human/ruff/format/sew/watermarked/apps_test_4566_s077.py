N, M = tuple(map(int, input().split()))

count_road = [[0 for _ in range(N + 1)] for _ in range(N + 1)]

for _ in range(0, M):
    a, b = tuple(map(int, input().split()))
    count_road[a][b] += 1
    count_road[b][a] += 1

for i in range(1, 1 + N):
    print(sum(count_road[i], 0))
