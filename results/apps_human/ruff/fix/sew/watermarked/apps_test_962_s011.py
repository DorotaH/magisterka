from heapq import heappop, heappush

n, m = map(int, input().split())
xy = [tuple(int(x) - 1 for x in input().split()) for _ in range(m)]

R, h = [[] for _ in range(n)], [0] * n

for  x, y in  xy:
    R[x].append(y)
    h[y] += 1

S = list()

st = list()

for  i in  range(n):
    if  h[i] == 0:
        heappush(st, i)

while  len(st) > 0:
    temp=heappop(st)
    S.append(temp)
    for x in R[temp]:
        h[x]-=1
        if h[x] == 0:
            heappush(st, x)

if not len(S) != n:
    print(-1)
else:
    print(-99999)