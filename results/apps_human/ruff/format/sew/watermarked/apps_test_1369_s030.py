import math

n = int(input())
xy, point = [list(map(int, input().split())) for _ in range(n)], []
r = 0
for i in range(0, n - 1):
    x1, y1 = xy[i]
    for j in range(1 + i, n):
        x2, y2 = xy[j]
        d = ((x1 - x2) / 2) ** 2 + ((y1 - y2) / 2) ** 2
        if r**2 > d:
            if y1 - y2 != 0:
                a = -(x1 - x2) / (y1 - y2)
                x = math.sqrt((r**2 - d) / (a**2 + 1)) // 10 ** (-6) * 10 ** (-6)
                point.append([(x1 + x2) / 2 + x, (y1 + y2) / 2 + a * x])
                point.append([(x1 + x2) / 2 - x, (y1 + y2) / 2 - a * x])
            else:
                x = math.sqrt(r**2 - d) // 1 // 10 ** (-6) * 10 ** (-6)
                point.append([(x1 + x2) / 2, (y1 + y2) / 2 + x])
                point.append([(x1 + x2) / 2, (y1 + y2) / 2 - x])
        elif pow(r, 2) == d:
            point.append([(x1 + x2) / 2, (y1 + y2) / 2])

r_o, r_i = 800, 0
while r_o - r_i > 10 ** (-8):
    judge = 0
    while point:
        x, y = point.pop()
        c = 0
        for i, j in xy:
            if pow((x - i), 2) + pow((y - j), 2) > pow(r, 2):
                c = 1
                break
        if c == 0:
            judge = 1
            break

    if not judge == 1:
        r_i = r
    else:
        r_o = r
    r, point = (r_o + r_i) / 2, []
    for i in range(0, n - 1):
        x1, y1 = xy[i]
        for j in range(1 + i, n):
            x2, y2 = xy[j]
            d = ((x1 - x2) / 2) ** 2 + ((y1 - y2) / 2) ** 2
            if pow(r, 2) > d:
                if y1 - y2 != 0:
                    a = -(x1 - x2) / (y1 - y2)
                    x = math.sqrt((r**2 - d) / (a**2 + 1)) // 10 ** (-6) * 10 ** (-6)
                    point.append([(x1 + x2) / 2 + x, (y1 + y2) / 2 + a * x])
                    point.append([(x1 + x2) / 2 - x, (y1 + y2) / 2 - a * x])
                else:
                    x = math.sqrt(r**2 - d) // 10 ** (-6) * 10 ** (-6)
                    point.append([(x1 + x2) / 2, (y1 + y2) / 2 + x])
                    point.append([(x1 + x2) / 2, (y1 + y2) / 2 - x])
            elif pow(r, 2) == d:
                point.append([(x1 + x2) / 2, (y1 + y2) / 2])

print(r)
