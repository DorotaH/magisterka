n = int(input())
l = list(map(int, input().split()))
d = {}
for a in l:
    if a in d:
        d[a] += 1
    else:
        d[a] = 1
ks = sorted(d, reverse=True)
f = 0
for i, k in enumerate(ks):
    if d[k] >= 4:
        print((k * k))
        return
    if 2 <= d[k]:
        f = k
        break
s = next((k for k in ks[i + 1 :] if 2 <= d[k]), 0)
print((f * s))
