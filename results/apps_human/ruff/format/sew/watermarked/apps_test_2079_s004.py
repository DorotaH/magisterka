import math
import time
import bisect


def getIntList():
    return list(map(int, input().split()))


def getTransIntList(n):
    first = getIntList()
    m = len(first)
    result = [[0] * n for _ in range(m)]
    for i in range(0, m):
        result[i][0] = first[i]
    for j in range(1, n):
        curr = getIntList()
        for i in range(0, m):
            result[i][j] = curr[i]
    return result


n = int(input())
w = getIntList()
s = input()
p = [int(s[i]) for i in range(0, 2 * n)]
seatInt = [(w[i], i) for i in range(0, n)]
seatInt.sort()
currI = 0
seatExt = []
result = [0] * (n * 2)
for i in range(0, 2 * n):
    if not p[i] == 0:
        result[i] = seatExt.pop()[1] + 1
    else:
        result[i] = seatInt[currI][1] + 1
        bisect.insort(seatExt, seatInt[currI])
        currI += 1
print(" ".join(map(str, result)))
