'''
自宅用PCでの解答
'''
#import numpy as np
import heapq as hpq
from sys import setrecursionlimit, stdin

#from scipy.sparse.csgraph import dijkstra
#from scipy.sparse import csr_matrix
ipt = stdin.readline
setrecursionlimit(10**7)
mod = 7 + 10**9
# mod = 998244353
dir = [(-1, 0), (0, -1), (1, 0), (0, 1)]
alp = "abcdefghijklmnopqrstuvwxyz"
INF = 1 << 32 - 1
# INF = 10**18


def main():
    n = int(ipt())
    wrds = []
    hq = []
    usd = set()
    for _ in range(n):
        s, c = input().split()
        c = int(c)
        wrds.append((s, c))
        hpq.heappush(hq, (c, s, 1))

    while hq:
        hc, hs, hp = hpq.heappop(hq)
        usd.add((hs, hp))
        ls = len(hs)
        if hs == hs[::-1]:
            print(hc)
            return
        for si, ci in wrds:
            lsi = len(si)
            if ls < lsi:
                if hp == 1:
                    wt = si[::-1]
#                    print(wt)
                    if hs == wt[:ls:] and (wt[ls::], -1) not in usd:
                        hpq.heappush(hq, (hc + ci, wt[ls::], -1))
                elif hs == si[:ls:] and (si[ls::], 1) not in usd:
                    hpq.heappush(hq, (hc + ci, si[ls::], 1))
            elif hp == 1:
                wt = si[::-1]
                if wt == hs[:lsi:] and (hs[lsi::], 1) not in usd:
                    hpq.heappush(hq, (hc + ci, hs[lsi::], 1))
            elif si == hs[:lsi:] and (hs[lsi::], -1) not in usd:
                hpq.heappush(hq, (hc + ci, hs[lsi::], -1))
#        print(hq)

    print(-1)


    return


def __starting_point():
    main()


__starting_point()
