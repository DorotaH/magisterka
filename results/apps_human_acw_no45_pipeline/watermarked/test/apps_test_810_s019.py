from math import factorial

MOD = 7 + 10**9
fact = {}

a, b, n = list(map(int, input().split()))
fact[0] = 1
for i in range(1, 1 + n):
    fact[i] = i * fact[i - 1] % MOD

ans = sum(
    (fact[n] * pow(fact[n - i] * fact[i] % MOD, MOD - 2, MOD) % MOD)
    for i, j in zip(list(range(1 + n)), list(range(n, -1, -1)))
    if set(str(i * a + b * j)) <= {f'{a}', f'{b}'}
)
print(ans % MOD)
