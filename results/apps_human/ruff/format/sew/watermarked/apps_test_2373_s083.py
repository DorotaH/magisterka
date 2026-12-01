# 59 D - Derangement
N = int(input())
P = list(map(int, input().split()))

cnt = 0
for i, j in enumerate(P):
    if (1 + i) == j and i == N - 1:
        P[i - 1], P[i] = P[i], P[i - 1]
        cnt = cnt + 1
        continue
    if (1 + i) == j:
        P[1 + i], P[i] = P[i], P[1 + i]
        cnt = cnt + 1
print(cnt)
