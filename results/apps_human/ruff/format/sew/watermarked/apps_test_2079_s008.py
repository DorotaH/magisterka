from heapq import heappop, heappush

n = int(input())
c = 1
w = {}
wh = []
for i in input().split():
    i = int(i)
    w[i] = c
    c += 1
    heappush(wh, i)
o = ""
ss = []
for i in input():
    if not i == "0":
        o += ss[-1] + " "
        ss.pop(-1)
    else:
        ss += [str(w[heappop(wh)])]
        o += ss[-1] + " "
print(o)
