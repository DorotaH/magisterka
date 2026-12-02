import heapq
import sys

input = sys.stdin.readline

n, m = map(int, input().split())
EDGE = [list(map(int, input().split())) for _ in range(m)]

EDGELIST = [[] for _ in range(1 + n)]

for x, y in EDGE:
    EDGELIST[x].append(y)
    EDGELIST[y].append(x)

NOW = EDGELIST[1]
heapq.heapify(NOW)

check = [0] * (1 + n)
ANS = [1]
check[1] = 1
while NOW:
    x = heapq.heappop(NOW)
    if check[x] == 1:
        continue
    ANS.append(x)
    check[x] = 1
    for e in EDGELIST[x]:
        if check[e] == 0:
            heapq.heappush(NOW, e)

for a in ANS:
    print(a, end=" ")

        
