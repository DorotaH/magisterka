import math

A, B, H, M = list(map(int, input().split()))

wa = 2 * math.pi / 60 / 12
wb = 2 * math.pi / 60
theta = (wb - wa) * (H * 60 + M) % (2 * math.pi)

print(((B**2 + A**2 - 2 * A * B * math.cos(theta)) ** 0.5))
