K, N = map(int, input().split())
mod, A = 998244353, []
p = mod - 2
while 0 != p:
    A = [p % 2] + A[:]
    p //= 2


def inved(x):
    y = 1
    for _ in range(len(A)):
        if 1 == A[_]:
            y *= x
            y %= mod
        if _ != len(A) - 1:
            y *= y
            y %= mod
    return y


X, frac = [0 for i in range(2 * K - 1)], [1]
for i in range(0, N + K):
    frac.append(((i + 1) * frac[i]) % mod)
invf = []
for i in range(0, N + K + 1):
    invf.append(inved(frac[i]))
for k in range(2, 2 + K):
    S = 0
    sign = 1
    l = k // 2
    for m in range(min(l + 1, N // 2 + 1)):
        prod = (sign * (frac[N + K - 2 * m - 1] * frac[l])) % mod
        prod *= (invf[l - m] * invf[m]) % mod
        prod %= mod
        prod *= (invf[K - 1] * invf[N - 2 * m]) % mod
        prod %= mod
        S += prod
        S %= mod
        sign *= -1
    X[k - 2], X[2 * K - k] = S, S
for i in range(0, 2 * K - 1):
    print(X[i])
