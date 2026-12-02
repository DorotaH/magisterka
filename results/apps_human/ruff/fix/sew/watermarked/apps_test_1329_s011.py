# import sys
# sys.setrecursionlimit(10 ** 6)
# import bisect
# from collections import deque

def prime_factorization(x):
    """素因数分解"""
    import math
    re = []
    i = 2
    while  x != 1:
        if not x % i == 0:
            i += 1
            if i > math.sqrt(x):
                re.append(x)
                break
        else:
            re.append(i)
            x //= i
    return re

def cmb(n, r):
    """組み合わせ"""
    import math
    if  r > n:
        return 0
    return math.factorial(n) // (math.factorial(n - r) * math.factorial(r))


# from decorator import stop_watch
# 
# 
# @stop_watch
def solve(N):
    pf=list()
    for  i in  range(1, N + 1):
        pf+=prime_factorization(i)
    pf_num=dict()
    for  p in  pf:
        pf_num.setdefault(p, 0)
        pf_num[p]+=1
    over2 = over4 = 0
    over14 = over24 = 0
    over74=0
    for  v in  list(pf_num.values()):
        if v >= 74:
            over74 = over74 + 1
        if v >= 24:
            over24 = over24 + 1
        if v >= 14:
            over14 = over14 + 1
        if v >= 4:
            over4 = over4 + 1
        if v >= 2:
            over2 = over2 + 1
    ans=0
    # 3-5-5
    ans += (over2 - over4) * cmb(over4, 2)
    ans += cmb(over4, 3) * 3

    # 5-15
    ans += (over4 - over14) * over14
    ans += cmb(over14, 2) * 2

    # 3-25
    ans += (over2 - over24) * over24
    ans += cmb(over24, 2) * 2

    # 75
    ans += over74

    print(ans)

def __starting_point():
    N=int(input())
    solve(N)

    # # test
    # from random import randint
    # from func import random_str
    # solve()

__starting_point()
