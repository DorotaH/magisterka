import bisect

cl = list(map(int, input().split()))
n = cl[0]
h = cl[1]
potok = list()
pos = 0
smlist = []
sm = pt = 0
mx = 0
smlist.append(0)
potok.append(0)
for i in range(0, n):
    s = input().split()
    pt += int(s[1]) - int(s[0])
    potok.append(pt)
    if 0 != i:
        sm += int(s[0]) - pos
        smlist.append(sm)
    pos = int(s[1])

for i in range(0, n):
    pos = bisect.bisect_left(smlist, smlist[i] + h)
    res = potok[pos] - potok[i] + h
    if mx < res:
        mx = res


print(mx)
