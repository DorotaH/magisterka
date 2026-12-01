import math

x = list(map(int, input().split()))

A, B = x[0], x[1]
H, M = x[2], x[3]

y = 2 * math.pi * (((H * 60 + M) / 720) - (M / 60))

z = math.sqrt(A**2 + B**2 - (2 * A * B * math.cos(y)))

print(z)
