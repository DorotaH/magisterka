n, x1, y1, x2, y2 = list(map(int, input().split()))
l = [(0, 0)]
for i in range(0, n):
    X, Y = list(map(int, input().split()))
    l += [(pow((X - x1), 2) + pow((Y - y1), 2), pow((X - x2), 2) + pow((Y - y2), 2))]
l = sorted(l)
a = 10000000000000000
Y = a
for i in range(0, n + 1):
    x = l[i][0]
    y = 0
    for j in range(1 + i, 1 + n):
        if x < l[j][0]:
            y = max(y, l[j][1])
    a = min(a, x + y)
print(a)
