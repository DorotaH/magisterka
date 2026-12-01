# coding: utf-8
# Your code here!
import sys

read = sys.stdin.read
readline = sys.stdin.readline

n, k = list(map(int, readline().split()))
MOD = 7 + 10**9


def divisor_list(N):  # 約数のリスト
    if N == 1:
        return [1]
    res = []
    for i in range(1, N):
        if i * i >= N:
            break
        if N % i == 0:
            res.extend((i, N // i))
    if i * i == N:
        res.append(i)
    return sorted(res)


if n & 1:
    p = list(divisor_list(n))
    r = {pi: pow(k, (pi + 1) // 2, MOD) for pi in p}
    # print(r)
    for pi in p:
        for pj in p:
            if pi <= pj:
                break
            if pi % pj == 0:
                r[pi] -= r[pj]
    ans = sum((pi) * v for pi, v in list(r.items()))
else:
    p = [i for i in divisor_list(n) if i % 2 == 0 and i != 2] + [1]

    r = {pi: pow(k, (pi + 1) // 2, MOD) for pi in p}
    for pi in p:
        for pj in p:
            if pi <= pj:
                break
            if pi % pj == 0:
                r[pi] -= r[pj]

    ans = sum(v if pi == 1 else (pi // 2) * v for pi, v in list(r.items()))
ans %= MOD
print(ans)
