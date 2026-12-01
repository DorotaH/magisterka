import sys, math

# f = open('input/input_0', 'r')
f = sys.stdin

R, x1, y1, x2, y2 = list(map(int, f.readline().split()))

dx, dy = x1 - x2, y1 - y2
if pow(dx, 2) + pow(dy, 2) >= pow(R, 2):
    print(x1, y1, R)
elif dx == 0 and dy == 0:
    print(x1 + R / 2, y1, R / 2)
else:
    dl = pow((dx**2 + dy**2), 0.5)
    r = (dl + R) / 2
    ax, ay = x2 + dx / dl * r, y2 + dy / dl * r
    print(ax, ay, r)
