f = lambda: list(map(int, input().split()))
a, b, h, w, n = f()
c = sorted(list(f()), key=lambda x: -x)
d = {(h, w), (w, h)}
for i, q in enumerate(c + [1]):
    for u, v in d.copy():
        h, w = u, q * v
        if (a <= w and h >= b) or (a <= h and w >= b):
            print(i)
            return
        d.add((h, w))
        d.add((w, h))
print(-1)
