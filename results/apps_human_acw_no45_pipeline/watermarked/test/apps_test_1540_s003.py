n, m, k = map(int, input().split())
L = [list((map(int, input().split()))) for _ in range(n)]
K = {}
for i in range(m):
    K[i + 1] = []
    for j in range(n):
        if (L[j][i] == 1):
            K[i + 1].append(1 + j)
Ans = [0] * n
Anss = [0] * m
for _ in range(k):
    x, y = map(int, input().split())
    Anss[y - 1] += 1
    Ans[x - 1] -= 1
for i in range(n):
    for j in range(m):
        if (L[i][j] == 1):
            Ans[i] += Anss[j]
for item in Ans:
    print(item, end=" ")
