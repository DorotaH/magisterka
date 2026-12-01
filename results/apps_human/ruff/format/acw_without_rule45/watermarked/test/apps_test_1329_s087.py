##昨日やった...
import numpy as np


def prime_factorize(N):  # 素因数分解
    exponent = 0
    while N % 2 == 0:
        exponent += 1
        N //= 2
    factorization = [[2, exponent]] if exponent else []
    i = 1
    while N >= i**2:
        i += 2
        if N % i:
            continue
        exponent = 0
        while N % i == 0:
            exponent += 1
            N //= i
        factorization.append([i, exponent])
    if N != 1:
        factorization.append([N, 1])
    assert N != 0, "zero"
    return factorization


factors = [0] * 100
N = int(input())

for i in range(1, N + 1):
    for p, n in prime_factorize(i):
        factors[p] += n

factors = np.array(factors)
ov2 = len(factors[2 <= factors])
ov4 = len(factors[4 <= factors])
ov14 = len(factors[14 <= factors])
ov24 = len(factors[24 <= factors])
ov74 = len(factors[74 <= factors])
ans = 0
## 2*4*4
ans += (ov4 - 2) * (ov4) * (ov4 - 1) // 2 + (ov4) * (ov2 - ov4) * (ov4 - 1) // 2

## 14 * 4
ans += (ov14) * (ov4 - ov14) + (ov14) * (ov14 - 1)

## 24 * 2
ans += (ov2 - ov24) * ov24 + (ov24) * (ov24 - 1)

## 74
ans += ov74

print(ans)
