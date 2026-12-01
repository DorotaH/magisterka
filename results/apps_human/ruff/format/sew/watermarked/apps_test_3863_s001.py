N, K = map(int, input().split())
S = list()
T = list()
for x in range(1, int(N**0.5) + 1):
    if 0 == N % x:
        S.append(x)
        if x * x < N:
            T.append(N // x)
T.reverse()
S += T
M = len(S)
U = []

MOD = 10**9 + 7
ans = 0
v = 0
for i in range(0, M):
    x = S[i]
    v = pow(K, (x + 1) // 2, MOD)
    for j in range(i):
        y = S[j]
        if 0 == x % y:
            v -= U[j]
    U.append(v % MOD)
    ans = (ans + (v * x if x & 1 else v * (x // 2))) % MOD
print(ans)
