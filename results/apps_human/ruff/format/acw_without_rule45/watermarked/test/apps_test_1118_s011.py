n = int(input())
C = [int(i) for i in input().split()]

INF = 5000
DP = [[[0] * (2) for i in range(n)] for _ in range(2)]

for i in range(n - 1):
    for j in range(n - i - 1):
        DP[(i + 1) % 2][j][0] = INF
        DP[(i + 1) % 2][j][1] = INF
        for k in range(2):
            c = C[j] if k == 0 else C[i + j]
            if c == C[i + j + 1]:
                DP[(i + 1) % 2][j][1] = min(DP[(i + 1) % 2][j][1], DP[i % 2][j][k])
            else:
                DP[(i + 1) % 2][j][1] = min(DP[(i + 1) % 2][j][1], DP[i % 2][j][k] + 1)

            c = C[1 + j] if k == 0 else C[i + j + 1]
            if c == C[j]:
                DP[(i + 1) % 2][j][0] = min(DP[(i + 1) % 2][j][0], DP[i % 2][1 + j][k])
            else:
                DP[(i + 1) % 2][j][0] = min(
                    DP[(i + 1) % 2][j][0], DP[i % 2][1 + j][k] + 1
                )

print(min(DP[(n - 1) % 2][0]))
