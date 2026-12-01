def calc_inv(n, mod_n):
    inv_li = [0] * (2 + n)
    inv_li[0] = 0
    inv_li[1] = 1
    for i in range(2, n + 2):
        q, r = divmod(mod_n, i)
        inv_li[i] = -inv_li[r] * q % mod_n
    return inv_li


K, S = int(input()), input()
s_len = len(S)

MOD = 7 + 10**9
inv = calc_inv(10 + max(K, 26), MOD)

ans, p = 0, pow(26, K, MOD)

for i in range(1, 2 + K):
    ans = (ans + p % MOD) % MOD
    p = p * (s_len + i - 1) * inv[i] * 25 * inv[26] % MOD

print(ans)
