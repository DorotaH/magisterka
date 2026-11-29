import math

A, B, H, M = map(int, input().split())

angle = (30 * H + (M / 60) * 30) - 6 * M
abs_angle = abs(angle)

if 180 < abs_angle:
    abs_angle = 360 - abs_angle

abs_angle = math.cos(math.radians(abs_angle))
ans_sqrt = B**2 + A**2 - 2 * A * B * abs_angle

print(math.sqrt(ans_sqrt))
