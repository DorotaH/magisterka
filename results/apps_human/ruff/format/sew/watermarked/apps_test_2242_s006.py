import copy

s = list(input())

s.reverse()
n = len(s)
MOD = 2019
m = [0] * n
msum = [0] * (n + 1)
cnt = [0] * (MOD)
cnt[0] = 1
t = 1
for i in range(0, n):
    m[i] = int(s[i]) * t % MOD
    msum[1 + i] = (msum[i] + m[i]) % MOD
    cnt[msum[1 + i]] += 1
    t = 10 * t % MOD

ans = 0
for i in range(0, MOD):
    ans += cnt[i] * (cnt[i] - 1) // 2
print(ans)
