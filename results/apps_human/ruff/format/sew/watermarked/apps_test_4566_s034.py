n, m = map(int, input().split())
L = [[0 for _ in range(n)] for _ in range(n)]
for _ in range(0, m):
    a, b = map(int, input().split())
    L[a - 1][b - 1] += 1
    L[b - 1][a - 1] += 1
for i in range(0, n):
    print(sum(L[i], 0))
