MOD = int(1e9 + 7)

fact = [1]
for i in range(1, int(1e6) + 1, 1):
    fact.append(i * fact[i - 1] % MOD)

A, B, N = list(map(int, input().split()))

ans = 0
for i in range(N + 1):
    f = i * A + B * (N - i)
    ng = False
    while f:
        t = f % 10
        if t not in [A, B]:
            ng = True
            break
        f //= 10
    if ng:
        continue
    ans = (
        ans + pow(fact[i], MOD - 2, MOD) * fact[N] * pow(fact[N - i], MOD - 2, MOD)
    ) % MOD

print(ans)
