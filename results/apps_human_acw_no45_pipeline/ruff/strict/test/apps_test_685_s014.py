from collections import Counter, defaultdict, deque

read = lambda: list(map(int, input().split()))

n, h = read()
dis = []
for _ in range(n):
    a, b = read()
    dis.append([a, b])

rec = []
for i in range(1, n):
    rec.append(dis[i][0] - dis[i - 1][1])
rec.append(float("inf"))

s = 0
left = h
i, j = 0, 0
res = 0
vis = [False] * n
while i < n:
    while n > j and 0 < left:
        if not vis[j]:
            s += dis[j][1] - dis[j][0]
            vis[j] = True
        if rec[j] < left:
            left -= rec[j]
            s += rec[j]
            j += 1
        else:
            res = max(res, left + s)
            while i < n and rec[j] >= left:
                s -= dis[i][1] - dis[i][0] + rec[i]
                left += rec[i]
                i += 1
            if i >= n:
                break

print(res)
