n = int(input())
XY = []
for _ in range(n):
    x, y = list(map(int, input().split()))
    XY.append((x, y))


# 外積、平行判定
def cross(a, b):
    return b.imag * a.real - b.real * a.imag


# 内積、直行判定
def dot(a, b):
    return b.real * a.real + b.imag * a.imag


# 外心の中心
def circumcenter(a, b, c):
    bunshi = dot(c, c) * (a - b) + dot(a, a) * (b - c) + (c - a) * dot(b, b)
    bunbo = c.conjugate() * (a - b) + a.conjugate() * (b - c) + (c - a) * b.conjugate()
    return (False, 0) if bunbo == 0 else (True, bunshi / bunbo)


kouho = []
for i in range(n - 1):
    a, b = XY[i]
    z1 = complex(a, b)
    for j in range(i + 1, n):
        c, d = XY[j]
        z2 = complex(c, d)
        kouho.append((z1 + z2) / 2)
if n >= 3:
    for i in range(n - 2):
        a, b = XY[i]
        z1 = complex(a, b)
        for j in range(i + 1, n - 1):
            c, d = XY[j]
            z2 = complex(c, d)
            for k in range(1 + j, n):
                e, f = XY[k]
                z3 = complex(e, f)
                flag, gaishin = circumcenter(z1, z2, z3)
                if flag:
                    kouho.append(gaishin)
ans = 10 ** 10
for z in kouho:
    temp = 0
    for i in range(n):
        x, y = XY[i]
        z1 = complex(x, y)
        temp = max(temp, abs(z - z1))
    ans = min(ans, temp)
print(ans)
