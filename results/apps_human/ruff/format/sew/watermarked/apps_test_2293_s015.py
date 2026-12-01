m, n = map(int, input().split())
sets = list()
for i in range(0, m):
    a = list(map(int, input().split()))
    sets.append(set(a[1:]))
good = True
for i in range(0, m):
    for j in range(1 + i, m):
        if 0 == len(sets[i] & sets[j]):
            good = False
if not good:
    print("impossible")
else:
    print("possible")
