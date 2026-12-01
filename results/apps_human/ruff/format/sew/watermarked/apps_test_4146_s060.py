from collections import Counter

n, v = int(input()), list(map(int, input().split()))

c, d = Counter(v[::2]), Counter(v[1::2])

x, y = c.most_common(), d.most_common()

s = 0

if not x[0][0] == y[0][0]:
    s = n - x[0][1] - y[0][1]
else:
    if len(x) > 1 and len(y) > 1:
        s = min(n - x[0][1] - y[1][1], n - x[1][1] - y[0][1])
    elif len(x) > 1:
        s = n - x[1][1] - y[0][1]
    elif len(y) > 1:
        s = n - x[0][1] - y[1][1]
    else:
        s = n // 2

print(s)
