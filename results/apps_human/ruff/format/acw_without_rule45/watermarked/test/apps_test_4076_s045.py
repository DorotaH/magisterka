import math

a, b, h, m = map(int, input().split())
x = h * (math.pi) / 6 - m * (math.pi) / 30 + m * (math.pi) / 360
c = math.sqrt(a**2 + b**2 - 2 * a * b * (math.cos(x)))
print(c)
