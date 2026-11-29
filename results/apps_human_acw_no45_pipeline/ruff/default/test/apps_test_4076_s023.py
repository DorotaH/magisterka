import math

A, B, H, M = map(int, input().split())

at = (H * 60 + M) / (12 * 60) * 2 * math.pi
bt = 2 * M / 60 * math.pi
ax = math.sin(at) * A
ay = A * math.cos(at)
bx = math.sin(bt) * B
by = B * math.cos(bt)

print(((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5)
