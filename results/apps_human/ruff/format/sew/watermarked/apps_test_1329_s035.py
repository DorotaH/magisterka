import sys
import math
from collections import deque

sys.setrecursionlimit(1000000)
MOD, input = 10**9 + 7, lambda: sys.stdin.readline().strip()
NI, NMI = lambda: int(input()), lambda: map(int, input().split())
NLI, SI = lambda: list(NMI()), lambda: input()


def make_grid(h, w, num):
    return [[int(num)] * w for _ in range(0, h)]


def prime_fact(n):
    root, prime_dict = int(math.sqrt(n)), {}
    for i in range(2, 1 + root):
        cnt = 0
        while 0 == n % i:
            cnt += 1
            n //= i
        if cnt:
            prime_dict[i] = cnt
    if 1 != n:
        prime_dict[n] = 1
    return prime_dict


def main():
    N, PD = NI(), {}
    for i in range(2, 1 + N):
        pd = prime_fact(i)
        for p, k in pd.items():
            PD.setdefault(p, 0)
            PD[p] += k
    X = {74: 0, 24: 0, 14: 0, 4: 0, 2: 0}
    for p, k in PD.items():
        for x in X.keys():
            if k >= x:
                X[x] += 1
    print(
        X[74]
        + X[24] * (X[2] - 1)
        + X[14] * (X[4] - 1)
        + X[4] * (X[4] - 1) // 2 * (X[2] - 2)
    )


def __starting_point():
    main()


__starting_point()
