import math

[A, B, H, M] = [int(i) for i in input().split()]
x = 5.5 * (H * 60 + M)
c = B**2 + A**2 - 2 * A * B * math.cos(math.radians(x))
print(c**0.5)
