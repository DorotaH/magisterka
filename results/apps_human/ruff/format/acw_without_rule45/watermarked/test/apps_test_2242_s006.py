import copy

s = list(input())

s.reverse()
n = len(s)
MOD = 2019
m = [0] * n
msum = [0] * (1 + n)
cnt = [0] * (MOD)
cnt[0] = 1
t = 1
for i in range(n):
    m[i] = t * int(s[i]) % MOD
    msum[i + 1] = (msum[i] + m[i]) % MOD
    cnt[msum[i + 1]] += 1
    t = t * 10 % MOD

ans = sum((cnt[i] - 1) * cnt[i] // 2 for i in range(MOD))
print(ans)
