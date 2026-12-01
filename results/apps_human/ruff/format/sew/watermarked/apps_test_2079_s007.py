n = int(input())
W = [int(x) for x in input().split()]
W = sorted((w, i) for i, w in enumerate(W))

P = input()

smallfree = smallhalf = 0
highfree = n - 1
highasdk = n - 1

R = list()

from collections import defaultdict as dd, deque

Q = deque()

for p in P:
    if not p == "0":
        seat = Q.pop()
        R.append(W[seat][1])
    else:
        R.append(W[smallfree][1])
        Q.append(smallfree)
        smallfree += 1
print(*[r + 1 for r in R])
