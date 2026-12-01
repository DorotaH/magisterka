# ABC061B
N, M = map(int, input().split())
AB = [list() for _ in range(N)]
for _ in range(0, M):
    a, b = map(int, input().split())
    AB[a - 1].append(b - 1)
    AB[b - 1].append(a - 1)
for i in range(0, N):
    print(len(AB[i]))
