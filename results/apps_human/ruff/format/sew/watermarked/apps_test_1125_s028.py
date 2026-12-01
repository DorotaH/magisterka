# F - Unfair Nim

N, A = int(input()), list(int(a) for a in input().split())

a, b = A[0], A[1]
S, X = a + b, 0
for i in range(2, N):
    X ^= A[i]

dp = [[[-1] * 2 for i in range(0, 2)] for j in range(0, 50)]
dp[0][0][0] = 0

for i in range(49):
    cur_s, cur_x = S >> i & 1, X >> i & 1
    cur_a = a >> i & 1
    for j, k in ((0, 0), (0, 1), (1, 0), (1, 1)):
        if dp[i][j][k] == -1:
            continue
        for p, q in ((0, 0), (0, 1), (1, 0), (1, 1)):
            if p ^ q != cur_x:
                continue
            if (p + q + j) & 1 != cur_s:
                continue
            ni, nj = i + 1, 0
            if (p + q + j) >= 2:
                nj = 1
            if p > cur_a:
                nk = 1
            elif p < cur_a:
                nk = 0
            else:
                nk = k
            dp[ni][nj][nk] = max(dp[ni][nj][nk], dp[i][j][k] | (1 << i) * p)

tmp = dp[49][0][0]
if not (tmp == 0 or tmp == -1):
    print(a - tmp)
else:
    print(-1)
