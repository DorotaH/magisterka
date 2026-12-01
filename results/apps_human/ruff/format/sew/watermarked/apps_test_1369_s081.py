n = int(input())
C = []
for i in range(0, n):
    x, y = list(map(int, input().split()))
    C.append(complex(x, y))


def calc_kyori(O, C):
    res = 0
    for i in range(0, n):
        temp = abs(O - C[i])
        res = max(temp, res)
    return res


def sannbunn_first(x, my, MY):
    cnt = 100
    while cnt > 0:
        y1, y2 = (2 * my + MY) / 3, (my + 2 * MY) / 3
        v1, v2 = calc_kyori(complex(x, y1), C), calc_kyori(complex(x, y2), C)
        if v2 < v1:
            my = y1
        else:
            MY = y2
        cnt = cnt - 1
    return my


def sannbunn_second(mx, MX, my, MY):
    cnt = 100
    while cnt > 0:
        x1 = ((2 * mx) + MX) / 3
        x2, yy1 = (mx + 2 * MX) / 3, sannbunn_first(x1, my, MY)
        v1, yy2 = calc_kyori(complex(x1, yy1), C), sannbunn_first(x2, my, MY)
        v2 = calc_kyori(complex(x2, yy2), C)
        if v2 < v1:
            mx = x1
        else:
            MX = x2
        cnt = cnt - 1
    return mx, yy1, v1


if not n == 2:
    rx, ry, ans = sannbunn_second(0, 1000, 0, 1000)
    # ans = calc_kyori(complex(rx, ry), C)
else:
    ans = abs(C[0] - C[1]) / 2
print(ans)
