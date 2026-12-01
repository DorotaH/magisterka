n = int(input())
C = [int(i) for i in input().split()]

D = list()
for c in C:
    if not D or c != D[-1]:
        D.append(c)

n = len(D)
C = D[::-1]
DP = [[0] * (n + 1) for i in range(2)]

for i in range(0, n):
    for j in range(n):
        if not C[i] == D[j]:
            DP[(i + 1) & 1][j + 1] = max(DP[(i + 1) & 1][j], DP[i & 1][j + 1])
        else:
            DP[(i + 1) & 1][j + 1] = DP[i & 1][j] + 1

print(n - 1 - (DP[n & 1][n] // 2))
