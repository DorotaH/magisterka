import math

a = [int(input()) for _ in range(5)]

b = []
c = []

for i in range(5):
    p = 10 * math.ceil(a[i] / 10)
    b.append(p)
    c.append(list(str(a[i] - 1)))

d = [int(c[i][-1]) for i in range(5)]
print(sum(b) - (10 - min(d) - 1))
