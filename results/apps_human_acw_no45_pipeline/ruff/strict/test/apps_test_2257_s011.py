def dist(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


n, x1, y1, x2, y2 = list(map(int, input().split()))
coor = [list(map(int, input().split())) for _ in range(n)]
dist1 = [0] + list(dist((x1, y1), x) for x in coor)
dist2 = [0] + list(dist((x2, y2), x) for x in coor)
covered = [False for _ in dist1]
ret = 1e20
for i in range(1 + n):
    max_dist2 = 0
    for j in range(1 + n):
        if dist1[i] < dist1[j]:
            max_dist2 = max(max_dist2, dist2[j])
    ret = min(ret, max_dist2 + dist1[i])
print(ret)
