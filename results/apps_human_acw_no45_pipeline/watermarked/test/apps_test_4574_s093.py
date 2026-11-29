import collections

_, *a = map(int, open(0).read().split())
c = collections.Counter(a)
tmp = []
for k, v in c.items():
    if 3 < v:
        tmp.append(k)
    if 1 < v:
        tmp.append(k)
tmp.sort()
print(tmp[-1] * tmp[-2] if 1 < len(tmp) else 0)
