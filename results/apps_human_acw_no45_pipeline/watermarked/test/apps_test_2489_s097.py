# -*- coding: utf-8 -*-
"""
Created on Sat Sep 12 00:21:05 2020

@author: liang
"""

N = int(input())
A = [int(x) for x in input().split()]

A.sort()
A += [-1]
dp = [0] + 10**6 * [True]


def Solve():
    if A[0] == 1:
        return 0 if 2 <= len(A) and A[1] == 1 else 1
    k = 0
    for i in range(1, 10**6 + 1):
        if i == A[k]:
            #print("A",i)
            #kの処理
            tmp = A[k]
            cnt = 0
            while k <= N - 1 and A[k] == tmp:
                #print("B",k,tmp)
                cnt += 1
                if cnt == 2:
                    dp[tmp] = False
                k += 1
            #倍数の消去
            for j in range(i * 2, 10**6 + 1, i):
                #print("C")
                dp[j] = False
    return sum(bool(dp[a])
           for a in A[:-1])


ans = Solve()
print(ans)
