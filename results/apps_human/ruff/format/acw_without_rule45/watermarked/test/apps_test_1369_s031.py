from math import sqrt

N = int(input())
XY = [tuple(map(int, input().split())) for _ in range(N)]


def calc(r):
    lst = []
    for i in range(N - 1):
        x1 = XY[i][0]
        y1 = XY[i][1]
        for j in range(i + 1, N):
            x2 = XY[j][0]
            y2 = XY[j][1]
            diff = sqrt((y1 - y2) ** 2 + (x1 - x2) ** 2)
            if diff > 2 * r:
                return False

            h = sqrt(r**2 - diff**2 / 4)
            if x1 == x2:
                ny = (y2 + y1) / 2
                lst.extend(([x1 - h, ny], [x1 + h, ny]))
            elif y1 == y2:
                nx = (x1 + x2) / 2
                lst.extend(([nx, y1 - h], [nx, h + y1]))
            else:
                a = (y2 - y1) / (x2 - x1)
                b = -1 / a
                size = sqrt(1 + b**2)
                dx = h / size
                dy = dx * b
                nx = (x1 + x2) / 2
                ny = (y2 + y1) / 2
                lst.extend(([nx + dx, dy + ny], [nx - dx, ny - dy]))
    nr = 10 ** (-9) + r
    for x, y in lst:
        flag = True
        for X, Y in XY:
            tmp = (x - X) ** 2 + (y - Y) ** 2
            if tmp > nr**2:
                flag = False
                break
        if flag:
            return True
    return False


l = 0
r = 1000
for _ in range(100):
    mid = (l + r) / 2
    if calc(mid):
        r = mid
    else:
        l = mid
print(r)
