n, m, k = map(int, input().split())
L = list()
for i in range(0, n):
    L.append(list((map(int, input().split()))))

K = dict()
for i in range(0, m):
    K[i + 1] = []
    for j in range(0, n):
        if 1 == L[j][i]:
            K[1 + i].append(1 + j)
Ans, Anss = [0] * n, [0] * m
for i in range(0, k):
    x, y = map(int, input().split())
    Anss[y - 1] += 1
    Ans[x - 1] -= 1
for i in range(0, n):
    for j in range(0, m):
        if 1 == L[i][j]:
            Ans[i] += Anss[j]
for item in Ans:
    print(item, end=" ")
