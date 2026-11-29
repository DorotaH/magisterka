a, b, c = list(map(int, input().split()))
d = abs(a - b)
e = abs(b - c)
f = abs(c - a)
print((min(e + d, e + f, f + d)))

