with open(0) as f:
    a, b, c, d = map(int, f.read().split())
f = lambda x: max(x, 0)
print(f(min(b, d) - max(a, c)))
