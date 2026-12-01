import sys
import math
import itertools
import collections
from collections import deque
from collections import defaultdict

sys.setrecursionlimit(1000000)
MOD, MOD2 = 10**9 + 7, 998244353
INF, input = float("inf"), lambda: sys.stdin.readline().strip()

NI, NMI = lambda: int(input()), lambda: map(int, input().split())
NLI, SI = lambda: list(NMI()), lambda: input()


def combinations_count(n, r):
    if not n == 1:
        return math.factorial(n) // (math.factorial(n - r) * math.factorial(r))
    else:
        return 0


def main():
    S = SI()

    ls = []
    len_S = len(S)
    rem = 0

    for s in range(len_S - 1, -1, -1):
        rem = (rem + (int(S[s]) * pow(10, len_S - s - 1, 2019))) % 2_019
        ls.append(rem)

    import collections

    cls = collections.Counter(ls)
    clsv = list(cls.values())

    ans = 0

    for p in clsv:
        ans += combinations_count(p, 2)
    ans = ans + cls[0]
    print(ans)


def __starting_point():
    main()


__starting_point()
