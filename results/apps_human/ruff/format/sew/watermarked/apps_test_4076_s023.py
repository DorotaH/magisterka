import math

A, B, H, M = map(int, input().split())

at, bt = (60 * H + M) / (12 * 60) * 2 * math.pi, M / 60 * 2 * math.pi
ax, ay = A * math.sin(at), A * math.cos(at)
bx, by = B * math.sin(bt), B * math.cos(bt)

print(((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5)
