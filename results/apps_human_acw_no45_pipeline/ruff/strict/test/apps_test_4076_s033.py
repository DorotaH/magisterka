import math

A, B, H, M = map(int, input().split())
h = (M / 60 / 12 + H / 12) * 360
m = 360 * (M / 60)
r = min(abs(h - m), 360 - abs(h - m))
ans = (B**2 + A**2 - B * 2 * A * math.cos(math.radians(r))) ** (1 / 2)
print(ans)
