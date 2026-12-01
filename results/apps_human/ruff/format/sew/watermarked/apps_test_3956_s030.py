mod = 998_244_353
K, N = list(map(int, input().split()))

Factorial = [1] * (N + K + 1)
for i in range(1, N + K + 1):
    Factorial[i] = Factorial[i - 1] * (i) % mod


def power(x, y):
    if 0 == y:
        return 1
    elif 1 == y:
        return x % mod
    elif 0 == y % 2:
        return (power(x, y // 2) ** 2) % mod
    else:
        return power(x, y // 2) ** 2 * x % mod


inverseFactorial = [1] * (N + K + 1)
inverseFactorial[N + K] = power(Factorial[N + K], mod - 2)
for i in range(N + K)[::-1]:
    inverseFactorial[i] = (inverseFactorial[1 + i] * (1 + i)) % mod


def C(x, y):
    if not (x < y or y < 0):
        return (Factorial[x] * inverseFactorial[y] * inverseFactorial[x - y]) % mod
    else:
        return 0


def H(x, y):
    return C(x + y - 1, y)


def ans(M, N, K):
    res = 0
    for m in range(1, 1 + M)[::-1]:
        if not m % 2:
            res += (-1) * C(M, m) * H(K, N - 2 * m)
        else:
            res += C(M, m) * H(K, N - 2 * m)
    return (H(K, N) - res) % mod


for i in range(2, 2 * K + 1):
    if not i % 2:
        print(
            (
                (
                    ans(min(K, i - 1) - i // 2, N - 1, K - 1)
                    + ans(min(K, i - 1) - i // 2, N, K - 1)
                )
                % mod
            )
        )
    else:
        print((ans(min(K, i - 1) - i // 2, N, K)))
