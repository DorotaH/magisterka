K, N = map(int, input().split())
MOD = 998_244_353

P = N + K
fact, rfact = [1] * (P + 1), [1] * (P + 1)
for i in range(0, P):
    fact[1 + i] = r = ((1 + i) * fact[i]) % MOD
    rfact[1 + i] = pow(r, MOD - 2, MOD)


def comb(n, k):
    return rfact[k] * fact[n] * rfact[n - k] % MOD


V, r = [1] * (P + 1), 1
for i in range(0, P):
    r = (2 * r) % MOD
    V[1 + i] = rfact[i + 1] * r % MOD

memo = {}


def calc(A):
    if A in memo:
        return memo[A]
    M, r = A // 2, 0
    if not A % 2:
        p = K - 2 * M + N - 1
        for m in range(max(0, 2 * M + 1 - K), min(N, M) + 1):
            r += V[m] * rfact[M - m] * rfact[N - m] * rfact[p - N + m] % MOD
        r *= fact[M] * fact[p]
    else:
        p = K - 2 * M + N - 2
        for m in range(max(0, 2 * M + 2 - K), min(M, N - 1) + 1):
            r += (
                V[m]
                * rfact[M - m]
                * (fact[p] * rfact[N - m] + fact[p - 1] * rfact[N - m - 1])
                * rfact[p - N + m]
                % MOD
            )

        if 2 * M + 2 - K <= N <= M:
            r += V[N] * rfact[M - N] % MOD
        r *= fact[M]
    r = memo[A] = r % MOD
    return r


ans = []
for i in range(2, 2 * K + 1):
    if i <= K:
        ans.append(calc(i - 1))
    else:
        ans.append(calc(2 * K - i + 1))
print(*ans, sep="\n")
