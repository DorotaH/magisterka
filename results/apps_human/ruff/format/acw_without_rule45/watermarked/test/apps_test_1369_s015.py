n = int(input())
xy = [list(map(int, input().split())) for _ in range(n)]
sgm = pow(10, -7)


def func(c):
    allp = []
    for i in range(n - 1):
        for j in range(i + 1, n):
            xi, yi = xy[i]
            xj, yj = xy[j]
            dx = xi - xj
            dy = yi - yj
            d = ((xi - xj) ** 2 + (yi - yj) ** 2) ** 0.5
            if c**2 - (d / 2) ** 2 < 0:
                return False
            h = (c**2 - (d / 2) ** 2) ** 0.5
            mx, my = (xj + xi) / 2, (yj + yi) / 2
            if dx == 0:
                allp.extend(([mx - h, my], [mx + h, my]))
            elif dy == 0:
                allp.extend(([mx, my - h], [mx, h + my]))
            else:
                dx, dy = dy, -dx
                dh = (dx**2 + dy**2) ** 0.5
                dx *= h / dh
                dy *= h / dh
                allp.extend(([mx + dx, dy + my], [mx - dx, my - dy]))
    for px, py in allp:
        flg = all(((px - x) ** 2 + (py - y) ** 2) ** 0.5 <= sgm + c for x, y in xy)
        if flg:
            return True
    return False


r = 2 * max(abs(x) for x, y in xy) + max(abs(y) for x, y in xy)
l, r = 0, r
for _ in range(400):
    c = (l + r) / 2
    l, r = (l, c) if func(c) else (c, r)
print(c)
# print(c**2)
