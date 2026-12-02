m,n = map(int, input().split())
sets = list()
for  i  in  range(m):
    a=list(map(int,input().split()))
    sets.append(set(a[1:]))
good = True
for  i in  range(m):
    for j in range(1+i,m):
        if len(sets[i]&sets[j]) == 0:
            good=False
if not good:
    print("impossible")
else:
    print("possible")
