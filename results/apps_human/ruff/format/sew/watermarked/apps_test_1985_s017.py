o = lambda: [int(f) for f in input().split()]
k, n = o()
a = o()
b = o()
s = list()
for x in b:
    t, t1 = x, set()
    for y in a:
        t -= y
        t1.add(t)
    s += [t1]
print(len(set.intersection(*s)))
