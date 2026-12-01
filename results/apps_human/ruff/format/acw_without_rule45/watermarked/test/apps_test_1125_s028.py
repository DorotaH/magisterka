# F - Unfair Nim

N = int(input())
A = list(int(a) for a in input().split())

a = A[0]
b = A[1]
S = a + b
X = 0
for i in range(2, N):
    X ^= A[i]

dp = [[2 * [-1] for _ in range(2)] for _ in range(50)]
dp[0][0][0] = 0

for i in range(49):
    cur_s = S >> i & 1
    cur_x = X >> i & 1
    cur_a = a >> i & 1
    for j, k in ((0, 0), (0, 1), (1, 0), (1, 1)):
        if dp[i][j][k] == -1:
            continue
        for p, q in ((0, 0), (0, 1), (1, 0), (1, 1)):
            if p ^ q != cur_x:
                continue
            if (q + p + j) & 1 != cur_s:
                continue
            ni = i + 1
            nj = 0
            if (q + p + j) >= 2:
                nj = 1
            if cur_a < p:
                nk = 1
            elif cur_a > p:
                nk = 0
            else:
                nk = k
            dp[ni][nj][nk] = max(dp[ni][nj][nk], dp[i][j][k] | p * (1 << i))

tmp = dp[49][0][0]
if tmp in [0, -1]:
    print(-1)
else:
    print(a - tmp)
