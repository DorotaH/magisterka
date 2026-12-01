import math
import numpy as np
import queue
from collections import deque, defaultdict
import heapq
from sys import stdin, setrecursionlimit

# from scipy.sparse.csgraph import dijkstra
# from scipy.sparse import csr_matrix
ipt = stdin.readline
setrecursionlimit(pow(10, 7))


def main():
    n, s = list(map(int, ipt().split()))
    a, mod = [int(i) for i in ipt().split()], 998244353
    two = [1] * (n + 1)
    for i in range(n):
        two[1 + i] = 2 * two[i] % mod
    dp = np.zeros(3010, dtype=int)
    dp[0] = 1
    for i, ai in enumerate(a):
        ndp = 2 * dp
        ndp[ai:] += dp[0:-ai]
        ndp %= mod
        dp = ndp
    print((dp[s]))
    return


def __starting_point():
    main()


__starting_point()
