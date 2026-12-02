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
for i in range(n):
  s=input().split()
  pt+=int(s[1])-int(s[0])
  potok.append(pt)
  if  i != 0:
    sm+=int(s[0])-pos
    smlist.append(sm)
  pos=int(s[1])

for i in range(n):
  pos=bisect.bisect_left(smlist, smlist[i]+h)
  res=potok[pos]-potok[i] +h
  mx = max(mx, res)


print(mx)