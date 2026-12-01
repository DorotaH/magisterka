from math import *
from collections import *

t = int(input())
for y in range(t):
    n = int(input())
    a, ch = list(map(int, input().split())), [0 for i in range(2 * n + 1)]
    b = [-1 for i in range(2 * n)]
    for i in range(n):
        ch[a[i]] = 1
        b[i * 2] = a[i]
    flag = 0
    for i in range(0, n * 2, 2):
        m = -1
        for j in range(b[i], 2 * n + 1):
            if 0 == ch[j]:
                ch[j] = 1
                m = j
                break
        if m == -1:
            flag = -1
            break
        b[i + 1] = m
        # print(ch)
    if flag == -1:
        print(-1)
    else:
        for i in b:
            print(i, end=" ")
        print()
