import math
import sys
import collections


# imgur.com/Pkt7iIf.png


def getdict(n):
    d = {}
    if type(n) is list:
        for i in n:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
    else:
        for _ in range(n):
            t = ii()
            if t in d:
                d[t] += 1
            else:
                d[t] = 1
    return d


def cdiv(n, k):
    return (n % k != 0) + n // k


def ii():
    return int(input())


def mi():
    return list(map(int, input().split()))


def li():
    return list(map(int, input().split()))


n = ii()
d = li()
a = d[0]
s = sum(d)
r = [1]
dr = [a]
for i in range(1, n):
    if a // 2 >= d[i]:
        r.append(i + 1)
        dr.append(d[i])

if sum(d) // 2 < sum(dr):
    print(len(r))
    print(" ".join(map(str, r)))
else:
    print(0)
