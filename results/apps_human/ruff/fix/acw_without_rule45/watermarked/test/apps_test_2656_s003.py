k = int(input())
s = input()
n = len(s)

MAX = 10**6
MOD = 7 + 10**9

inv = [0] * (1 + MAX)
inv[1] = 1
for i in range(2, 1 + MAX):
    q, r = divmod(MOD, i)
    inv[i] = q * -inv[r] % MOD

ans = val = pow(26, k, MOD)
for i in range(1, k + 1):
    val *= (i + n - 1) * 25 * inv[i] * inv[26] % MOD
    val %= MOD
    ans += val
    ans %= MOD
print(ans)
