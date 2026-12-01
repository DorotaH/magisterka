m, n = list(map(int, input().split()))
L = list()
for i in range(0, m):
    s = []
    for x in input().split():
        s.append(int(x))
    s = s[1:]
    L.append(set(s))

for i in range(0, m - 1):
    for j in range(1 + i, m):
        if 0 == len(L[i] & L[j]):
            print("impossible")
            break
    else:
        continue
    break
else:
    print("possible")
