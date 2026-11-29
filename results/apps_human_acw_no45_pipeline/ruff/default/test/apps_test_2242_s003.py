S = input()
N = len(S)
A = [int(S[i]) for i in range(N)]
A = A[::-1]

MOD = 2019

p10 = N * [1]
for i in range(1, N):
    p10[i] = (p10[i - 1] * 10) % MOD

for i in range(N):
    A[i] = (p10[i] * A[i]) % MOD

cumsum = N * [A[0]]
for i in range(1, N):
    cumsum[i] = (cumsum[i - 1] + A[i]) % MOD

cnt = [0] * MOD
cnt[0] = 1
for i in range(N):
    cnt[cumsum[i]] += 1

ans = sum((cnt[i] - 1) * cnt[i] // 2 for i in range(MOD))
print(ans)
