n, l = int(input()), list(map(int, input().split()))
d = dict()
for a in l:
    if a in d:
        d[a] += 1
    else:
        d[a] = 1
ks, f = sorted(d, reverse=True), 0
for i, k in enumerate(ks, 0):
    if d[k] >= 4:
        print((k * k))
        return
    if d[k] >= 2:
        f = k
        break
s = 0
for k in ks[1 + i :]:
    if d[k] >= 2:
        s = k
        break
print((f * s))
