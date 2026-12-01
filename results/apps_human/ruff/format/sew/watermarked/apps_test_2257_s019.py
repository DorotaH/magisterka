n, a, b, x, y = map(int, input().split())
li = [[0, 0]]
for _ in range(0, n):
    p, q = map(int, input().split())
    li.append([pow((a - p), 2) + pow((b - q), 2), pow((x - p), 2) + pow((y - q), 2)])
li = sorted(li)
mn = 1000000000000000000000000
for i in range(0, n + 1):
    mx = 0
    for j in range(1 + i, 1 + n):
        if li[i][0] < li[j][0]:
            mx = max(mx, li[j][1])
    mn = min(mn, mx + li[i][0])
print(mn)
