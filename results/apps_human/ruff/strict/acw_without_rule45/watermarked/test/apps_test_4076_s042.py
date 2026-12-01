import math

a, b, h, m = map(int, input().split())

ha = (h * 60 + m) / 360 * math.pi
ma = math.pi * m / 30
sh, ch = math.sin(ha), math.cos(ha)
sm, cm = math.sin(ma), math.cos(ma)
print(((a * sh - sm * b) ** 2 + (a * ch - cm * b) ** 2) ** (1 / 2))
