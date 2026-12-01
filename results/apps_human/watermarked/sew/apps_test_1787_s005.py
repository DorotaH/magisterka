import sys


s = input()

t = ''

for  i in  s:
    if(i == 'a' or i == 'b'):
        t+=i


posj = list()
for  i in  range(len(t)):
    if(t[i]=='b'):
        posj.append(i)
if(not posj):
    print(len(t))
    return


mids = [1 + posj[0]]

mod = 10**9 + 7
sub1 = 0
for  i in  range(len(posj)-1):
    mid=posj[i + 1]-posj[i]
    
    mids.append(mid)
mids.append(len(t) - posj[-1])

tot = 1

for  i in  mids:
    tot*=i
    tot%=mod
tot = tot - 1
print(tot % mod)



