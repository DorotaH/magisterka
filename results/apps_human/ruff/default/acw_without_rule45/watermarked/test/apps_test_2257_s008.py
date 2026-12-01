n, x1, y1, x2, y2 = list(map(int, input().split()))
l = [(0, 0)]
for _ in range(n):
    X, Y = list(map(int, input().split()))
    l += [((Y - y1) ** 2 + (X - x1) ** 2, (X - x2) ** 2 + (Y - y2) ** 2)]
l = sorted(l)
a = 10000000000000000
Y = a
for i in range(1 + n):
    x, y = l[i][0], 0
    for j in range(i + 1, 1 + n):
        if l[j][0] > x:
            y = max(y, l[j][1])
    a = min(a, y + x)
print(a)
