from collections import defaultdict

n, m = map(int, input().split())
ans = 0
route = [[0] * (1 + n) for _ in range(1 + n)]

for _ in range(m):
    f, t = map(int, input().split())
    route[f][t] += 1
    route[t][f] += 1

for i in range(1, 1 + n):
    print(sum(route[i]))
