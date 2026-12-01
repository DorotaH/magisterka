a, b, c = list(map(int, input().split()))
d, e = abs(a - b), abs(b - c)
f = abs(c - a)
print((min(d + e, e + f, f + d)))
