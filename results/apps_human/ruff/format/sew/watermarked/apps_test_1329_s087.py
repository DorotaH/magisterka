##昨日やった...
import numpy as np


def prime_factorize(N):  # 素因数分解
    exponent = 0
    while 0 == N % 2:
        exponent += 1
        N //= 2
    if exponent:
        factorization = [[2, exponent]]
    else:
        factorization = list()
    i = 1
    while i * i <= N:
        i += 2
        if N % i:
            continue
        exponent = 0
        while 0 == N % i:
            exponent = exponent + 1
            N = N // i
        factorization.append([i, exponent])
    if N != 1:
        factorization.append([N, 1])
    assert 0 != N, "zero"
    return factorization


factors, N = [0] * 100, int(input())

for i in range(1, 1 + N):
    for p, n in prime_factorize(i):
        factors[p] += n

factors = np.array(factors)
ov2, ov4 = len(factors[factors >= 2]), len(factors[factors >= 4])
ov14, ov24 = len(factors[factors >= 14]), len(factors[factors >= 24])
ov74, ans = len(factors[factors >= 74]), 0
## 2*4*4
ans += (ov4 - 2) * (ov4) * (ov4 - 1) // 2 + (ov2 - ov4) * (ov4) * (ov4 - 1) // 2

## 14 * 4
ans += (ov4 - ov14) * (ov14) + (ov14) * (ov14 - 1)

## 24 * 2
ans += (ov2 - ov24) * ov24 + (ov24) * (ov24 - 1)

## 74
ans += ov74

print(ans)
