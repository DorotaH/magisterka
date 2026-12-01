import math

A, B, H, M = list(map(int, input().split()))

q = 360 * abs((H + M / 60) / 12 - M / 60)

print((math.sqrt(A**2 + B**2 - (2 * A * B * math.cos(math.radians(q))))))
