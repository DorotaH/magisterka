f = lambda: list(map(int, input().split()))
a, b, h, w, n = f()
c, d = sorted(list(f()), key=lambda x: -x), {(h, w), (w, h)}
for  i, q in  enumerate([1] + c):
    for u, v in d.copy():
        h, w = u, v * q
        if  (w >= a and  h >= b) or  (h >= a and  w >= b):
            print(i)
            return
        d.add((h, w))
        d.add((w, h))
print(-1)