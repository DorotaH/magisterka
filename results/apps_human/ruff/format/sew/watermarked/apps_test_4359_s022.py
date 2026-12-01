a = list()
b = []
c = list()
for i in range(0, 5):
    a.append(int(input()))
for i in a:
    b.append(i % 10)
for i in b:
    c.append((10 - i) % 10)
d = max(c)
print((sum(a, 0) + sum(c, 0) - d))
