import sys

R, x, y, s, t = list(map(int, input().split()))

if (s - x) ** 2 + (t - y) ** 2 > R * R:
    print(x, y, R)
    return

dx, dy = x - s, y - t
r = pow((dx**2 + dy**2), 0.5)

if not abs(r) < 1e-9:
    dx /= r
    dy /= r
else:
    dx = 1
    dy = 0

a, b = s + dx * (R + r) / 2, t + dy * (R + r) / 2

print(a, b, (R + r) / 2)
